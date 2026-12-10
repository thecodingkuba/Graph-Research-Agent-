"""Build a recovery search from phrases actually present in the original question."""

import re
from .language import object_schema
from .lexical import STOP, normalize_concepts


class RecoveryReader:
    def __init__(self, reader):
        self.reader = reader

    def __getattr__(self, key):
        return getattr(self.reader, key)

    def intent(self, query):
        first = re.split(r"(?<=[.!?])\s+", query.strip(), maxsplit=1)[0]
        words = re.findall(r"[^\W_]+", first, re.UNICODE)
        content = set(range(len(words))) - {
            i for i, w in enumerate(words) if w.casefold() in STOP or len(w) < 2
        }
        vocabulary = list(
            dict.fromkeys(
                " ".join(words[i : i + width])
                for width in (1, 2, 3)
                for i in range(len(words) - width + 1)
                if all(j in content for j in range(i, i + width))
            )
        )
        if len(vocabulary) < 2:
            return ()
        identifiers = dict(enumerate(vocabulary, 1))
        field = {"type": "integer", "minimum": 1, "maximum": len(identifiers)}

        def choose(o):
            ids = [o["setting_id"], o["mechanism_id"]]
            if any(type(i) is not int or i not in identifiers for i in ids):
                raise ValueError("Select two supplied phrase IDs")
            return [identifiers[i] for i in ids]

        chosen = self.reader.call(
            "Design a search requiring two complementary concepts to appear in a paper. Select "
            "one numbered phrase for the scientific subject or problem setting, and a distinct "
            "phrase for the specific mechanism, measurement or intervention. Prefer short specific "
            "phrases. Avoid generic words like methods, improvements, data or measures on their own.",
            {"question": first, "numbered_phrases": identifiers},
            choose,
            60,
            schema=object_schema(setting_id=field, mechanism_id=field),
        )
        terms = self.reader.focus(first)
        groups = []
        for anchor in chosen:
            tokens = {w[:5] for w in anchor.casefold().split() if len(w) > 2}
            synonyms = [t for t in terms if any(w[:5] in tokens for w in t.casefold().split())]
            groups.append(tuple(dict.fromkeys((anchor, *synonyms))))
        return normalize_concepts(tuple(groups)) if chosen[0] != chosen[1] else ()
