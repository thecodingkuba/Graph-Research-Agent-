"""Check the scope of proposed high information-gain rewards against the new source text."""

from functools import lru_cache
import re
from .language import LanguageModel, object_schema
from .lexical import STOP


def stem(word):
    word = word.casefold()
    if word.endswith("ies"):
        return word[:-3] + "y"
    return word[:-1] if len(word) > 3 and word.endswith("s") else word


def terms(text):
    return {stem(w) for w in re.findall(r"[^\W_]+", text) if len(w) > 1}


@lru_cache(maxsize=256)
def setting_words(llm, query):
    first = re.split(r"(?<=[.!?])\s+", query.strip(), maxsplit=1)[0]
    stop = STOP | set(
        "methods features measures improve reliable changing compare determine decide based separate specific techniques approaches".split()
    )
    words = list(
        dict.fromkeys(w for w in re.findall(r"[^\W_]+", first) if w.casefold() not in stop and len(w) > 1)
    )
    if not words:
        return ()
    ids = dict(enumerate(words, 1))

    def check(o):
        return tuple(ids[i] for i in o["ids"] if type(i) is int and i in ids)

    return llm.call(
        "Which one or two indexed words name the scientific system, phenomenon "
        "or central method that the question specifically investigates? Prefer the object studied "
        "over generic analysis operations. Select IDs from the question itself.",
        {"question": first, "words": ids},
        check,
        50,
        schema=object_schema(
            ids={
                "type": "array",
                "minItems": 1,
                "maxItems": 2,
                "items": {"type": "integer", "minimum": 1, "maximum": len(ids)},
            }
        ),
    )


def scoped_gain(llm, query, previous, new, score, reason):
    if score != 2:
        return score, reason
    anchors = setting_words(llm, query)
    source = " ".join(e["title"] + " " + e["excerpt"] for e in new)
    overlap = terms(source) & terms(" ".join(anchors))

    def validate(o):
        return o["material"], o["same_setting"], o["transferable"], o["quote"].strip()

    material, applicable, transfer, quote = llm.call(
        "Audit a proposed maximum information-gain reward. Give a short exact quotation from a NEW "
        "source sentence that states the additional concrete result or mechanism, or an empty string. "
        "Does it materially extend what the prior bank already established? Does the study address "
        "the scientific setting or mechanism named in the question, or give a specific technique that "
        "might transfer? A common statistical word is insufficient. Grade only what the new source "
        "sentences actually state. Never attribute an application in the question to an unrelated study.",
        {
            "question": query,
            "question_subject_words": anchors,
            "prior_bank": llm.bank(previous),
            "new_source": llm.bank(new),
        },
        validate,
        170,
        schema=object_schema(
            quote={"type": "string", "maxLength": 350},
            material={"type": "boolean"},
            same_setting={"type": "boolean"},
            transferable={"type": "boolean"},
        ),
    )
    verified = len(terms(quote)) >= 4 and any(quote.casefold() in e["excerpt"].casefold() for e in new)
    excluded = STOP | set(
        "across between high low using based learning approach framework methods features feature measures measure metrics metric different data information mechanism mechanisms specific system domain accurate improvement performance general study studies task techniques".split()
    )
    query_terms = terms(query) - {stem(w) for w in excluded}
    literal = query_terms & terms(source)
    if verified and material and ((applicable and overlap) or len(literal) >= 2):
        return 2, "New, in-scope source statement: " + quote
    if verified and (transfer or (applicable and overlap)):
        return 1, "Related source detail or possible transfer: " + quote
    return 0, "The source check found insufficient support for a distinct contribution to this query."


class ScopedRewardModel(LanguageModel):
    def judge(self, query, before, new):
        score, reason = super().judge(query, before, new)
        return scoped_gain(self, query, before, new, score, reason)
