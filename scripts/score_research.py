"""Aggregate blinded, human-adjudicated facet and next-read judgments."""

import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np


def interval(delta, rng):
    delta = np.array(delta)
    if len(delta) < 2:
        return None
    draws = rng.choice(delta, (10000, len(delta)), replace=True).mean(1)
    return np.quantile(draws, [0.025, 0.975]).tolist()


def summarize(key, briefs, candidates, reference):
    rows = {k["id"]: k for k in key}
    scores = defaultdict(lambda: defaultdict(list))
    claim_counts, violation_counts = defaultdict(list), defaultdict(list)

    def validate(items, kind):
        ids = [x["id"] for x in items]
        if len(ids) != len(set(ids)) or set(ids) != {k for k in rows if k.startswith(kind)}:
            raise ValueError(f"Missing, duplicate, or unknown {kind} review identifiers")

    validate(briefs, "brief-")
    for item in briefs:
        row = rows[item["id"]]
        bits = item["grades"]
        if (
            len(bits) != len(item["facets"])
            or not bits
            or any(type(b) != int or b not in (0, 1) for b in bits)
        ):
            raise ValueError("All facets need an adjudicated binary grade before aggregation")
        pair = (row["arm"], row["budget"])
        scores[pair][row["family"]].append(float(np.mean(bits)))
        for field, grade, counts in (
            ("claim_review", "supported", claim_counts),
            ("constraint_review", "violated", violation_counts),
        ):
            for record in item.get(field, []):
                bit = record[grade]
                if type(bit) != int or bit not in (0, 1):
                    raise ValueError(f"Each {field} item needs a binary {grade} grade")
                counts[pair].append(bit)
    means = {
        pair: {f: float(np.mean(xs)) for f, xs in families.items()} for pair, families in scores.items()
    }
    summary = []
    rng = np.random.default_rng(0)
    for (arm, budget), families in sorted(means.items()):
        claim_bits = claim_counts[(arm, budget)]
        constraint_bits = violation_counts[(arm, budget)]
        row = {
            "arm": arm,
            "budget": budget,
            "families": len(families),
            "coverage": float(np.mean(list(families.values()))),
            "claims_reviewed": len(claim_bits),
            "citation_support_precision": float(np.mean(claim_bits)) if claim_bits else None,
            "constraints_reviewed": len(constraint_bits),
            "constraint_violations": sum(constraint_bits),
        }
        matched = means.get((reference, budget))
        if matched is not None:
            if set(matched) != set(families):
                raise ValueError("Paired arms cover different families")
            delta = [families[f] - matched[f] for f in sorted(families)]
            row.update(paired_delta=float(np.mean(delta)), ci95=interval(delta, rng))
        summary.append(row)
    next_results = {}
    if candidates is not None:
        validate(candidates, "next-")
        by_state = defaultdict(list)
        for item in candidates:
            grade = item["grade_0_1_2"]
            if type(grade) != int or grade not in (0, 1, 2):
                raise ValueError("Each pooled next-read item needs a 0–2 grade")
            k = rows[item["id"]]
            for nomination in k["nominations"]:
                by_state[(nomination["arm"], k["family"], k["query_index"], k["step"])].append(grade == 2)
        family_rates = defaultdict(lambda: defaultdict(list))
        for (arm, family, _, _), hits in by_state.items():
            family_rates[arm][family].append(float(np.mean(hits)))
        next_results = {
            arm: float(np.mean([np.mean(xs) for xs in fam.values()])) for arm, fam in family_rates.items()
        }
    return {"briefs": summary, "next_read_direct_evidence_rate": next_results}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--key", type=Path, required=True)
    p.add_argument("--adjudicated", type=Path, required=True)
    p.add_argument("--next-read", type=Path)
    p.add_argument("--reference", default="gnn")
    a = p.parse_args()
    read = lambda f: json.loads(f.read_text())
    print(
        json.dumps(
            summarize(
                read(a.key), read(a.adjudicated), read(a.next_read) if a.next_read else None, a.reference
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
