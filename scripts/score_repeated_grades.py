"""Score all frozen grade repeats; the original prespecified result remains separately recorded."""

from collections import Counter, defaultdict
import gzip
import json
import pandas as pd

from cache_confirmatory_slates import RUN, OUT, read, dump
from confirmatory_statistics import compare
from score_confirmatory import agent_measures, read_gz


def main():
    p = pd.read_parquet(
        RUN / "litsearch/papers.parquet", columns=["title", "abstract", "openalex_id"]
    ).set_index("openalex_id")
    queries = {r["id"]: r for r in read(OUT / "external-queries.json")}
    groups = {q: r["group"] for q, r in queries.items()}
    original = read(OUT / "agent-per-query.json")
    counts = {}
    measures = {}
    votes = defaultdict(dict)
    summary = {}
    for arm, data in original.items():
        for q, old in data.items():
            base = read_gz(RUN / "external-traces" / f"{q}-{arm}.json.gz")
            checks = [old]
            for rep in (1, 2):
                grade = read(RUN / "regrades" / f"{q}-{arm}-grade{rep}.json")
                assert grade["source"] == base["job_id"] and grade["repeat"] == rep
                checks.append(
                    agent_measures(
                        {**base, "original": grade["original"], "repaired": grade["repaired"]},
                        row=queries[q],
                        papers=p,
                    )
                )
            rec = {
                w: {m: [v[w][m] for v in checks] for m in ("grounded", "ordinary", "plausible")}
                for w in ("original", "repaired")
            }
            votes[arm][q] = rec
    for metric in ("grounded", "ordinary"):
        hist = Counter(
            sum(v[w][metric])
            for rows in votes.values()
            for v in rows.values()
            for w in ("original", "repaired")
        )
        counts[metric] = dict(
            cases=sum(hist.values()),
            unanimous=hist[0] + hist[3],
            split=hist[1] + hist[2],
            vote_count=dict(hist),
        )
    for k in ("original", "repeat_1", "repeat_2", "majority"):

        def value(v):
            if k == "majority":
                return int(sum(v) >= 2)
            return v[("original", "repeat_1", "repeat_2").index(k)]

        summary[k] = {}
        for a, rs in votes.items():
            summary[k][a] = {
                w: sum(value(r[w]["grounded"]) for r in rs.values()) for w in ("original", "repaired")
            }
        left = {q: value(r["repaired"]["grounded"]) for q, r in votes["wide-ppo"].items()}
        right = {q: value(r["original"]["grounded"]) for q, r in votes["ranked"].items()}
        measures[k] = compare(left, right, groups)
    dump(
        OUT / "grader-repeat-results.json", dict(agreement=counts, success_counts=summary, paired=measures)
    )
    with gzip.open(OUT / "grader-repeat-votes.json.gz", "wt") as fp:
        json.dump(votes, fp)


if __name__ == "__main__":
    main()
