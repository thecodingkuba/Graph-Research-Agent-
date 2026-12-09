"""Mask agent identities for a first-finding review and join grades after review."""

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

OUT = Path("agent_outputs/scaled-selector-20261209")
REVIEW = OUT / "review"


def load(path):
    return json.loads(path.read_text())


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def make_packet():
    chosen = load(OUT / "graph-selection.json")["selected"]
    packet, key = [], []
    for index in range(0, 20, 2):
        arms = sorted(
            ("ranked", "prior", "supervised", chosen),
            key=lambda arm: hashlib.sha256(f"scaled-masked|{index}|{arm}".encode()).digest(),
        )
        for slot, arm in enumerate(arms):
            directory = OUT / "test" / f"{arm}-s0" / f"q{index:03}"
            trace = load(directory / "trace.json")
            assessed = load(directory / "assessment.json")
            published = assessed["released_answer"]["findings"]
            finding = next(iter(published or trace["answer"]["findings"]), None)
            evidence = {r["evidence_id"]: r for r in trace["evidence"]}
            label = f"{index:02}{chr(ord('A') + slot)}"
            packet.append(
                {
                    "id": label,
                    "query": trace["query"],
                    "titles": [s["title"] for s in trace["steps"][:4]],
                    "finding": finding["text"] if finding else None,
                    "sources": [
                        {k: evidence[ref][k] for k in ("title", "excerpt")}
                        for ref in (finding["refs"] if finding else [])
                    ],
                }
            )
            key.append(
                {
                    "id": label,
                    "arm": arm,
                    "published": bool(published),
                    "automated_pass": assessed["passed"],
                    "directory": str(directory.relative_to(OUT)),
                }
            )
    REVIEW.mkdir(exist_ok=True)
    save(REVIEW / "packet.json", packet)
    save(REVIEW / "key.json", key)


def merge_grades():
    grades = load(REVIEW / "grades.blind.json")
    key = load(REVIEW / "key.json")
    assert len(grades) == len(key) == 40 and set(grades) == {r["id"] for r in key}
    counts = defaultdict(Counter)
    rows = []
    for r in key:
        g = grades[r["id"]]
        assert g["grade"] in {"direct", "partial", "background", "off-topic", "empty"}
        row = {**r, **g}
        rows.append(row)
        at = counts[r["arm"]]
        at["reviewed"] += 1
        at["published"] += r["published"]
        at["automated_pass"] += r["automated_pass"]
        at["direct"] += g["grade"] == "direct"
        at["published_direct"] += r["published"] and g["grade"] == "direct"
        at["withheld_direct"] += not r["published"] and g["grade"] == "direct"
        at["passed_but_first_finding_not_direct"] += r["automated_pass"] and g["grade"] != "direct"
    save(REVIEW / "review.json", {"counts": counts, "cases": rows})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("mask", "merge"))
    if parser.parse_args().action == "mask":
        make_packet()
    else:
        merge_grades()
