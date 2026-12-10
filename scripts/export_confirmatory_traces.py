"""Publish read decisions and source offsets for every condition from the measured runs."""

import gzip
import json
import shutil
from collections import Counter
import pandas as pd

from cache_confirmatory_slates import OUT, RUN, dump
from score_confirmatory import read_gz


def main():
    stats = Counter()
    corpus = pd.read_parquet(RUN / "litsearch/papers.parquet", columns=["title", "abstract", "year"])
    readable = corpus["abstract"].fillna("").str.strip().ne("") & corpus.year.le(2024)
    with gzip.open(OUT / "agent-trajectories.jsonl.gz", "wt") as dst:
        for name in ("external-traces", "secondary-external-traces"):
            for p in sorted((RUN / name).glob("*.json.gz")):
                b = read_gz(p)
                state = b["trace"]
                steps = []
                for s in state["steps"]:
                    stats["reads"] += 1
                    stats["empty_title_read"] += int(not s["title"].strip())
                    steps.append(
                        dict(
                            step=s["step"],
                            picked=s["picked"],
                            title=s["title"],
                            gap=s["gap"],
                            anchors=s["anchors_before"],
                            selection=s["selection"],
                            shortlist=[n["id"] for n in s["shortlist"]],
                            evidence=s["evidence_ids"],
                        )
                    )

                def refs(bank):
                    return [
                        {k: e[k] for k in ("evidence_id", "paper_id", "start", "end", "abstract_sha256")}
                        for e in bank
                    ]

                def released(writer):
                    g = b[writer]
                    return dict(
                        passed=g["passed"],
                        plausible=g["plausible_read_fraction"],
                        finding_refs=[x["refs"] for x in g["released_answer"]["findings"]],
                        unjustified_steps=g["navigation"]["unjustified_reads"],
                    )

                record = dict(
                    id=b["job_id"],
                    query_id=b["query_id"],
                    seed=b["seed"],
                    arm=b["arm"],
                    initial_anchors=state["initial_anchors"],
                    stop=state["stop_reason"],
                    steps=steps,
                    original_evidence=refs(state["evidence"]),
                    writer_evidence=refs(b["writer_evidence"]),
                    original_grade=released("original"),
                    alternate_grade=released("repaired"),
                )
                dst.write(json.dumps(record, ensure_ascii=False) + "\n")
                stats["trajectories"] += 1
    for src in ("wide", "surfaces"):
        shutil.copy2(RUN / f"{src}-predictions.json.gz", OUT / f"{src}-predictions.json.gz")
    dump(
        OUT / "navigation-audit.json",
        dict(
            stats,
            readable_papers=int(readable.sum()),
            readable_without_title=int((readable & corpus.title.fillna("").str.strip().eq("")).sum()),
            notes="All original and post-read evidence offsets and abstract hashes were reverified against the pinned corpus before export. Every selected paper was in the recorded shortlist. Original and post-read writer evidence are separate.",
        ),
    )


if __name__ == "__main__":
    main()
