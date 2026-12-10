"""Paired evaluation of a true sequential update on previously unused adaptive test groups."""

import gzip
import hashlib
import json
import shutil
from collections import defaultdict

import numpy as np
import pandas as pd

from cache_confirmatory_slates import OUT, RUN, dump, read
from confirmatory_statistics import compare
from score_confirmatory import agent_measures, agent_table, read_gz


def main():
    run = RUN / "online"
    manifest = read(OUT / "online-manifest.json")
    native = {r["id"]: r for r in read(OUT / "native-source-queries.json")}
    rows = {r["id"]: r for r in read(OUT / "external-queries.json")}
    old = {r["group"] for r in read(OUT / "full-agent-manifest.json")}
    expected = {r["id"] for r in manifest["test"]}
    groups = {q: rows[q]["group"] for q in expected}
    assert len(expected) == len(set(groups.values())) == 236 and not set(groups.values()) & old
    p = pd.read_parquet(
        RUN / "litsearch/papers.parquet", columns=["openalex_id", "title", "abstract"]
    ).set_index("openalex_id")
    test = defaultdict(dict)
    dev = defaultdict(dict)
    seeds = {r["id"]: r["seed"] for r in manifest["test"]}
    train = []
    seen = set()
    real_train = {r["id"] for r in manifest["train"]}
    with gzip.open(OUT / "online-trajectories.jsonl.gz", "wt") as f:
        for path in sorted((run / "episodes").glob("*.json.gz")):
            b = read_gz(path)
            q = b["query_id"]
            uid = b["job_id"]
            seed = b["seed"]
            if uid.startswith("online-test-"):
                arm = b["arm"]
                assert seed == seeds[q] and q not in test[arm]
                result = agent_measures(b, row=rows[q], papers=p)
                test[arm][q] = result
                steps = b["trace"]["steps"]
                pub = dict(
                    id=uid,
                    query_id=q,
                    seed=seed,
                    weight_sha256=b["weight_sha"],
                    arm=arm,
                    scope="external-test",
                    reads=[
                        dict(
                            picked=s["picked"],
                            gap=s["gap"],
                            rank=s["selection"]["shortlist_rank"],
                            candidates=[v["id"] for v in s["shortlist"]],
                        )
                        for s in steps
                    ],
                    original_refs=[
                        dict(
                            paper=e["paper_id"], start=e["start"], end=e["end"], sha256=e["abstract_sha256"]
                        )
                        for e in b["trace"]["evidence"]
                    ],
                    writer_refs=[
                        dict(
                            paper=e["paper_id"], start=e["start"], end=e["end"], sha256=e["abstract_sha256"]
                        )
                        for e in b["writer_evidence"]
                    ],
                )
            else:
                steps = b["steps"]
                gold = set(native[q]["gold"])
                chosen = [s["picked"] for s in steps]
                assert len(chosen) == len(set(chosen)) <= 8 and all(
                    s["picked"] == s["shortlist"][s["rank"] - 1] for s in steps
                )
                hit = int(bool(gold & set(chosen)))
                if uid.startswith("online-train-"):
                    assert q not in seen and q in real_train
                    train.append(dict(q=q, seed=seed, hit=hit, reads=len(steps)))
                    seen.add(q)
                else:
                    arm = uid.rsplit("-s", 1)[0].split(q + "-")[1]
                    dev[arm].setdefault(q, {})[seed] = hit
                pub = dict(
                    id=uid,
                    query_id=q,
                    seed=seed,
                    weight_sha256=b["weight_sha"],
                    scope="native-training" if q in real_train else "native-development",
                    reads=[
                        {
                            k: s[k]
                            for k in (
                                "picked",
                                "rank",
                                "gap",
                                "gain",
                                "bank_before",
                                "new_evidence",
                                "shortlist",
                            )
                        }
                        for s in steps
                    ],
                    evidence=b["evidence"],
                )
            f.write(json.dumps(pub) + "\n")
    assert (
        len(train) == 1152
        and set(test) == {"wide-initial", "wide-online"}
        and all(set(x) == expected for x in test.values())
    )
    assert set(dev) == {"wide-initial", "wide-online"}
    assert all(
        set(x) == set(manifest["development"]) and all(set(v) == {0, 1, 2} for v in x.values())
        for x in dev.values()
    )

    def values(arm, metric):
        return {
            q: r["read_gold"] if metric == "read_gold" else r["repaired"]["grounded"]
            for q, r in test[arm].items()
        }

    effects = {
        k: compare(values("wide-online", k), values("wide-initial", k), groups)
        for k in ("read_gold", "grounded")
    }
    dev_avg = {k: {q: float(np.mean(list(v.values()))) for q, v in rs.items()} for k, rs in dev.items()}
    seed_effects = {}
    for seed in range(3):
        arm_values = {
            arm: {q: x for q, x in values(arm, "read_gold").items() if seeds[q] == seed}
            for arm in ("wide-online", "wide-initial")
        }
        seed_effects[seed] = compare(arm_values["wide-online"], arm_values["wide-initial"], groups)
    by_read = {
        arm: [
            sum(r["first_gold"] is not None and r["first_gold"] <= k for r in cases.values())
            for k in range(1, 9)
        ]
        for arm, cases in test.items()
    }
    for arm, cumulative_counts in by_read.items():
        assert cumulative_counts[-1] == sum(values(arm, "read_gold").values())
    changed = [q for q in expected if test["wide-initial"][q]["opened"] != test["wide-online"][q]["opened"]]
    first_changed = sum(
        test["wide-initial"][q]["opened"][:1] != test["wide-online"][q]["opened"][:1] for q in expected
    )
    dump(
        OUT / "online-results.json",
        dict(
            train_sessions=len(train),
            train_reads=sum(r["reads"] for r in train),
            native_dev_sessions=384,
            development=compare(
                dev_avg["wide-online"], dev_avg["wide-initial"], {q: q for q in manifest["development"]}
            ),
            test=agent_table(test),
            test_effects=effects,
            seed_effects=seed_effects,
            source_found_by_read=by_read,
            changed_paths=len(changed),
            changed_first_paper=first_changed,
        ),
    )
    dump(OUT / "online-per-query.json", test)
    shutil.copy(run / "training.json", OUT / "online-training.json")
    shutil.copy(run / "events.jsonl", OUT / "online-events.jsonl")
    for s in range(3):
        src = run / f"checkpoints/update-6-s{s}.pt"
        assert (
            hashlib.sha256(src.read_bytes()).hexdigest()
            == read(run / "training.json")[f"update-6-s{s}"]["weight_sha"]
        )
        shutil.copy(src, OUT / f"checkpoints/online-ppo-s{s}.pt")


if __name__ == "__main__":
    main()
