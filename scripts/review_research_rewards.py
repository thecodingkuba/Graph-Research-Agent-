"""Export a blinded sample of training rewards and matched pairs for judge calibration."""

import argparse
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import json
import random

from run_research import save_json


def review_sample(run, limit, rng):
    sample, total = [], 0
    for trace in sorted(run.glob("update-*/train-*/trace.json")):
        state = json.loads(trace.read_text())
        for step in state["steps"]:
            total += 1
            index = total - 1 if total <= limit else rng.randrange(total)
            if index >= limit:
                continue
            start = step["bank_size_before"]
            bank = state["evidence"]
            row = {
                "query": state["query"],
                "prior_evidence": bank[:start],
                "new_evidence": [bank[e - 1] for e in step["evidence_ids"]],
                "paper": {"id": step["picked"], "title": step["title"]},
                "human_score_0_1_2": None,
            }
            private = {
                "trace": str(trace.relative_to(run)),
                "step": step["step"],
                "judge_score": step["reward"],
            }
            if index == len(sample):
                sample.append((row, private))
            else:
                sample[index] = (row, private)
    if not total:
        raise ValueError("No training decisions in the supplied run")
    rng.shuffle(sample)
    reviews, key = [], []
    tied = defaultdict(dict)
    for i, (row, private) in enumerate(sample):
        uid = f"read-{i:04d}"
        reviews.append({"id": uid, **row})
        key.append({"id": uid, **private})
        if private["judge_score"] == 2:
            # The judge sees source, title and excerpt, in order, for the prior bank.
            prior = tuple((e["paper_id"], e["title"], e["excerpt"]) for e in row["prior_evidence"])
            tied[(row["query"], prior)].setdefault(row["paper"]["id"], uid)
    pairs = []
    for group in tied.values():
        for a, b in combinations(group.values(), 2):
            pairs.append({"first": a, "second": b, "preferred_first_second_or_tie": None})
    rng.shuffle(pairs)
    return reviews, key, pairs[:limit]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("training_run", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--limit", type=int, default=100)
    p.add_argument("--seed", type=int, default=0)
    args = p.parse_args()
    if args.limit < 1:
        p.error("Use a positive sample limit")
    reviews, key, pairs = review_sample(args.training_run, args.limit, random.Random(args.seed))
    args.out.mkdir(parents=True, exist_ok=False)
    save_json(args.out / "reads.json", reviews)
    save_json(args.out / "key.json", key)
    save_json(args.out / "pairs.json", pairs)
    print(f"{len(reviews)} blinded reads and {len(pairs)} matched pairs in {args.out}")


if __name__ == "__main__":
    main()
