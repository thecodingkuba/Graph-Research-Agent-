"""Show the fixed qualitative sample with arm names hidden during inspection."""

import gzip
import hashlib
import json
import sys
from cache_confirmatory_slates import OUT, RUN, read


def views(uid):
    order = sorted(
        ("ranked", "wide-ppo"), key=lambda a: hashlib.sha256(("blind|" + a + "|" + uid).encode()).digest()
    )
    for label, arm in zip(("A", "B"), order, strict=True):
        with gzip.open(RUN / "external-traces" / (uid + "-" + arm + ".json.gz"), "rt") as f:
            yield label, arm, json.load(f)


def main():
    ids = read(OUT / "trajectory-audit-sample.json")["ids"]
    for uid in ids[int(sys.argv[1]) : int(sys.argv[2])]:
        for label, arm, b in views(uid):
            trace = b["trace"]
            if label == "A":
                print("\n", uid, trace["query"])
            print(label, "first 3:", " | ".join(s["title"] for s in trace["steps"][:3]))
            print(
                "opened-paper evidence:",
                " / ".join(
                    p["title"] + " — " + p["excerpt"][:250]
                    for p in sorted(b["writer_evidence"], key=lambda p: -p["passage_score"])[:2]
                ),
            )
            print(
                "released:",
                " / ".join(p["text"][:180] for p in b["repaired"]["released_answer"]["findings"])
                or "(no findings)",
            )


if __name__ == "__main__":
    main()
