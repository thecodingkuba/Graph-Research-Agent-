"""Snapshot-specific BM25 lookup over the same titles and abstracts as dense retrieval."""

import hashlib
import os
from functools import lru_cache
from pathlib import Path
import re
import sqlite3
from tempfile import NamedTemporaryFile


STOP = set(
    "a an the of or and how why what which where when who can could do does did is are be been has have with without using used their in to than at by on between from under based as for that these those which methods approach approaches improve use help compare research scientific study evidence studies reported".split()
)


def normalize_concepts(groups):
    """Retain specific terms and allow a compound's meaningful head noun to match on its own."""
    generic = set(
        "improve improved improving improvement improvements better novel novelty new "
        "technique techniques system systems model models method methods approach approaches "
        "research study studies problem challenge application applications performance effectiveness "
        "effective development learning optimization using proposed".split()
    )
    normalized = []
    for group in groups:
        terms = []
        for phrase in group:
            words = re.findall(r"[^\W_]+", phrase.casefold())
            if not words or all(w in STOP or w in generic for w in words):
                continue
            terms.append(phrase)
            head = words[-1]
            if len(words) > 1 and head not in STOP and head not in generic:
                terms.append(head)
        normalized.append(tuple(dict.fromkeys(terms)))
    return tuple(normalized) if len(normalized) == 2 and all(normalized) else ()


class LiteratureIndex:
    def __init__(self, directory, cutoff, titles, abstracts, eligible):
        h = hashlib.sha256()
        with (directory / "papers.parquet").open("rb") as fp:
            for block in iter(lambda: fp.read(1048576), b""):
                h.update(block)
        # The eligible rows include both the snapshot visibility mask and the abstract requirement.
        import numpy as np

        rows = sorted(eligible)
        h.update(np.asarray(rows, dtype="<i8").tobytes())
        cache = Path.home() / ".cache" / "graph-research-agent" / "bm25"
        cache.mkdir(parents=True, exist_ok=True)
        path = cache / f"v1-{cutoff}-{h.hexdigest()}.db"
        if not path.is_file():
            with NamedTemporaryFile(dir=cache) as tmp:
                db = sqlite3.connect(tmp.name)
                try:
                    db.execute(
                        "CREATE VIRTUAL TABLE papers USING fts5(title, abstract, content='', tokenize='porter unicode61')"
                    )
                    db.executemany(
                        "INSERT INTO papers(rowid,title,abstract) VALUES (?,?,?)",
                        ((i + 1, titles[i], abstracts[i]) for i in rows),
                    )
                    db.commit()
                finally:
                    db.close()
                try:
                    os.link(tmp.name, path)
                except FileExistsError:
                    pass
        self.db = sqlite3.connect(path.as_uri() + "?mode=ro&immutable=1", uri=True)

    @lru_cache(maxsize=256)
    def search(self, text, limit=300):
        words = re.findall(r"[^\W_]+", text.casefold(), re.UNICODE)[:110]
        terms = [w for w in words if len(w) > 1 and w not in STOP]
        phrases = [a + " " + b for a, b in zip(words, words[1:]) if a in terms and b in terms]
        expression = " OR ".join('"' + t + '"' for t in dict.fromkeys(terms + phrases))
        if not expression:
            return ()
        return tuple(
            row[0] - 1
            for row in self.db.execute(
                "SELECT rowid FROM papers WHERE papers MATCH ? ORDER BY bm25(papers,3,1), rowid LIMIT ?",
                (expression, limit),
            )
        )

    @lru_cache(maxsize=256)
    def concepts(self, query, phrases):
        """Retrieve papers mentioning specific multiword concepts, including their inflections."""
        import math

        candidates = {}
        for text, weight in [(query, 1), *((s, 1.5) for s in phrases)]:
            words = re.findall(r"[^\W_]+", text.casefold())[:100]
            for width in (2, 3):
                for start in range(len(words) - width + 1):
                    fragment = words[start : start + width]
                    if any(w in STOP or len(w) < 2 for w in fragment):
                        continue
                    term = '"' + " ".join(fragment) + '"'
                    candidates[term] = max(candidates.get(term, 0), weight)
        scores = {}
        for term, weight in candidates.items():
            n = self.db.execute("SELECT count(*) FROM papers WHERE papers MATCH ?", (term,)).fetchone()[0]
            if not 1 <= n <= 1500:
                continue
            relevance = weight * math.log1p(2000 / n)
            for rank, (row,) in enumerate(
                self.db.execute(
                    "SELECT rowid FROM papers WHERE papers MATCH ? "
                    "ORDER BY bm25(papers,3,1),rowid LIMIT 60",
                    (term,),
                ),
                1,
            ):
                scores[row - 1] = scores.get(row - 1, 0) + relevance / (15 + rank)
        return tuple(sorted(scores, key=lambda i: (-scores[i], i))[:200])

    @lru_cache(maxsize=128)
    def intersection(self, groups):
        """Require at least one expression for each of the question's two core concepts."""

        def expressions(group):
            exact = []
            for term in group:
                words = re.findall(r"[^\W_]+", term.casefold())[:8]
                if not words:
                    continue
                exact.append('"' + " ".join(words) + '"')
                # Keep abbreviations searchable even when an adjacent qualifier is absent.
                for raw in re.findall(r"\b[A-Z][A-Z0-9]{1,6}\b", term):
                    exact.append('"' + raw.lower() + '"')
            return " OR ".join(dict.fromkeys(exact))

        fields = [expressions(group) for group in groups]
        if len(fields) != 2 or not all(fields):
            return ()
        expr = " AND ".join("(" + g + ")" for g in fields)
        return tuple(
            row[0] - 1
            for row in self.db.execute(
                "SELECT rowid FROM papers WHERE papers MATCH ? ORDER BY bm25(papers,3,1),rowid LIMIT 250",
                (expr,),
            )
        )
