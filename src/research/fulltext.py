"""Find answer spans in an opened paper's abstract and its best-matching body paragraphs."""

import math
import re
from collections import Counter

from .lexical import STOP

WORDS = re.compile(r"[^\W_]+")


def best_body_paragraphs(question, paragraphs, limit=3):
    tokens = [WORDS.findall(p.casefold()) for p in paragraphs]
    if not tokens:
        return []
    terms = set(WORDS.findall(question.casefold())) - STOP
    lengths = [len(t) for t in tokens]
    avg = max(1.0, sum(lengths) / len(lengths))
    freq = [Counter(t) for t in tokens]
    df = {term: sum(term in f for f in freq) for term in terms}
    idf = {term: math.log1p((len(tokens) - v + 0.5) / (v + 0.5)) for term, v in df.items()}

    def score(i):
        scale = 1.2 * (0.25 + 0.75 * lengths[i] / avg)
        return sum(idf[t] * (2.2 * freq[i][t]) / (freq[i][t] + scale) for t in terms if freq[i][t])

    return [i for i in sorted(range(len(tokens)), key=lambda i: (-score(i), i))[:limit]]


def read_paper(question, abstract, paragraphs, extractor):
    """Return paired abstract and expanded predictions, with exact passage indices."""
    opened = [(-1, abstract)] + [(i, paragraphs[i]) for i in best_body_paragraphs(question, paragraphs)]
    candidates = []
    for i, text in opened:
        out = extractor.extract(question, text)
        margin = out["margin"] if out["margin"] is not None else -1e6
        span = out["span"] if margin > 0 else ""
        start = text.find(span) if span else -1
        if span and start < 0:
            raise ValueError("Answer span not found in its passage")
        candidates.append(dict(passage=i, answer=span, margin=margin, start=start))
    return dict(
        abstract=candidates[0],
        expanded=max(candidates, key=lambda v: v["margin"]),
        opened=[i for i, _ in opened],
    )
