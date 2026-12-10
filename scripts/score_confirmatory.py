"""Score frozen external predictions and verified trajectories after inference."""

from collections import Counter, defaultdict
import gzip
import hashlib
import json
import sys

import numpy as np
import pandas as pd

from cache_confirmatory_slates import OUT, RUN, read, dump
from confirmatory_statistics import bootstrap, by_group, compare, holm, topics


def read_gz(path):
    with gzip.open(path, "rt") as fp:
        return json.load(fp)


def retrieval_measures(ids, gold):
    ranks = [i for i, k in enumerate(ids, 1) if k in gold]
    first = min(ranks, default=9999)
    assert len(ids) == len(set(ids))
    return {
        **{f"hit{k}": float(first <= k) for k in (1, 5, 8, 20, 50)},
        "rr50": 1 / first if ranks else 0.0,
        "recall8": sum(r <= 8 for r in ranks) / len(gold),
    }


def score_retrieval(rows, groups, topic):
    batches = [read_gz(RUN / f"{part}-predictions.json.gz") for part in ("wide", "surfaces")]
    qs = {r["id"] for r in rows}
    assert all(set(batch) == qs for batch in batches)
    curves = defaultdict(dict)
    by_query = {}
    for r in rows:
        uid = r["id"]
        gold = set(r["gold"])
        pred = {arm: ids for batch in batches for arm, ids in batch[uid].items()}
        assert "gat-decoder" in pred
        vals = {k: retrieval_measures(v, gold) for k, v in pred.items()}
        for phase in ("supervised", "ppo"):
            vals[phase] = {
                m: float(np.mean([vals[f"{phase}-s{s}"][m] for s in range(3)])) for m in vals["fused-sage"]
            }
        for arm, metrics in vals.items():
            curves[arm][uid] = metrics
        by_query[uid] = vals
    methods = {}
    for arm, cases in curves.items():
        group_values = {
            m: by_group({k: r[m] for k, r in cases.items()}, groups) for m in next(iter(cases.values()))
        }
        methods[arm] = {m: float(np.mean(list(v.values()))) for m, v in group_values.items()}
        methods[arm]["hit8_ci"] = np.quantile(
            bootstrap(list(group_values["hit8"].values())), [0.025, 0.975]
        ).tolist()

    def vec(phase):
        return {q: r["hit8"] for q, r in curves[phase].items()}

    prim = {
        "R1": compare(vec("ppo"), vec("supervised"), groups, topic),
        "R2": compare(vec("supervised"), vec("fused-sage"), groups, topic),
    }
    variants = {"seed_deltas": {}, "origin": {}}
    for s in range(3):
        variants["seed_deltas"][s] = compare(vec(f"ppo-s{s}"), vec(f"supervised-s{s}"), groups)
    for origin in ["manual", "inline"]:
        want = {r["id"] for r in rows if r["origin"].startswith(origin)}
        variants["origin"][origin] = {}
        for ar in ("fused-sage", "ppo", "supervised", "pretrained-title", "bm25"):
            selected = {q: v for q, v in vec(ar).items() if q in want}
            g = by_group(selected, groups)
            variants["origin"][origin][ar] = dict(
                queries=len(selected), groups=len(g), hit8=np.mean(list(g.values()))
            )
    dump(
        OUT / "retrieval-results.json", dict(methods=methods, primary_unadjusted=prim, sensitivity=variants)
    )
    with gzip.open(OUT / "retrieval-per-query.json.gz", "wt") as fp:
        json.dump(by_query, fp)
    return prim


def agent_measures(bundle, *, row, papers):
    state = bundle["trace"]
    query = row["query"]
    gold = set(row["gold"])
    assert state["query"] == query and state["training"] is False and state["read_budget"] == 8
    steps = state["steps"]
    opened = [s["picked"] for s in steps]
    assert len(opened) <= 8 and len(opened) == len(set(opened))
    for s in steps:
        assert (
            s["picked"] in {v["id"] for v in s["shortlist"]}
            and s["title"] == papers.at[s["picked"], "title"]
        )
    n = len(opened)
    hits = [i for i, p in enumerate(opened, 1) if p in gold]
    result = dict(
        reads=n,
        read_gold=int(bool(hits)),
        first_gold=min(hits) if hits else None,
        stop=state["stop_reason"],
        selector_ranks=[s["selection"]["shortlist_rank"] for s in steps],
        offered_counts=[len(s["shortlist"]) for s in steps],
        gold_offered=any(any(t["id"] in gold for t in s["shortlist"]) for s in steps),
        original_bank=len(state["evidence"]),
        opened=opened,
        original_gold_in_bank=any(e["paper_id"] in gold for e in state["evidence"]),
    )
    for writer, evidence in [("original", state["evidence"]), ("repaired", bundle["writer_evidence"])]:
        grade = bundle[writer]
        if grade["integrity_errors"]:
            raise ValueError((bundle["job_id"], writer, grade["integrity_errors"]))
        idx = {e["evidence_id"]: e for e in evidence}
        for e in evidence:
            source = papers.at[e["paper_id"], "abstract"]
            assert e["paper_id"] in opened and e["excerpt"] == source[e["start"] : e["end"]]
            assert hashlib.sha256(source.encode()).hexdigest() == e["abstract_sha256"]
        approved = {f["text"] for f in grade["released_answer"]["findings"]}
        linked = []
        for f in grade["finding_grades"]:
            if f["text"] not in approved or not f["direct"]:
                continue
            assert f["witness_verified"] and any(c["responds"] for c in f["extractive_checks"])
            # The grounded writer quotes one exact excerpt per finding.
            assert len(f["refs"]) == 1
            e = idx[f["refs"][0]]
            if f["witness"] in e["excerpt"]:
                linked.append(e["paper_id"])
        result[writer] = dict(
            grounded=int(grade["passed"] and bool(set(linked) & gold)),
            ordinary=int(bool(grade["passed"])),
            gold_in_bank=any(e["paper_id"] in gold for e in evidence),
            plausible=grade["plausible_read_fraction"],
            released=len(approved),
            gold_cited=int(
                any(
                    idx[i]["paper_id"] in gold
                    for f in grade["released_answer"]["findings"]
                    for i in f["refs"]
                )
            ),
            direct_ids=linked,
        )
    return result


def agent_table(arms):
    ret = {}
    for arm, data in arms.items():
        cases = list(data.values())
        ret[arm] = {
            "n": len(cases),
            "reads": sum(r["reads"] for r in cases),
            "read_gold": sum(r["read_gold"] for r in cases),
            "mean_picks": float(np.mean([r["reads"] for r in cases])),
            "gold_offered": sum(r["gold_offered"] for r in cases),
            "mean_first_gold_if_found": float(np.mean([r["first_gold"] for r in cases if r["read_gold"]]))
            if any(r["read_gold"] for r in cases)
            else None,
            "original_bank": float(np.mean([r["original_bank"] for r in cases])),
            "offered_mean": float(np.mean([x for r in cases for x in r["offered_counts"]])),
            "stops": dict(Counter(r["stop"] for r in cases)),
        }
        for writer in ("original", "repaired"):
            w = [r[writer] for r in cases]
            ret[arm][writer] = {
                k: sum(r[k] for r in w)
                for k in ("grounded", "ordinary", "gold_in_bank", "gold_cited", "released")
            }
            ret[arm][writer]["plausible"] = float(np.mean([r["plausible"] for r in w]))
    return ret


def score_agents(rows, groups, topic, secondary=False):
    p = pd.read_parquet(
        RUN / "litsearch/papers.parquet", columns=["openalex_id", "title", "abstract"]
    ).set_index("openalex_id", verify_integrity=True)
    lookup = {r["id"]: r for r in rows}
    manifest = read(OUT / "full-agent-manifest.json")
    seed = {r["id"]: r["seed"] for r in manifest}

    def load(folder):
        arms = defaultdict(dict)
        for f in sorted((RUN / folder).glob("*.json.gz")):
            b = read_gz(f)
            q = b["query_id"]
            a = b["arm"]
            assert f.name == q + "-" + a + ".json.gz" and seed[q] == b["seed"] and q not in arms[a]
            arms[a][q] = agent_measures(b, row=lookup[q], papers=p)
        return arms

    arms = load("external-traces")
    assert set(arms) == {"wide-ppo", "ranked"} and all(set(x) == set(seed) for x in arms.values())
    primary = compare(
        {q: r["repaired"]["grounded"] for q, r in arms["wide-ppo"].items()},
        {q: r["original"]["grounded"] for q, r in arms["ranked"].items()},
        groups,
        topic,
    )
    dump(OUT / "agent-results.json", agent_table(arms))
    dump(OUT / "agent-per-query.json", arms)
    if secondary:
        others = load("secondary-external-traces")
        pr = read(OUT / "secondary-protocol.json")
        assert set(others) <= set(pr["arms"])
        paired = set(pr["sample"]).intersection(*(set(others.get(k, {})) for k in pr["arms"]))
        if not paired:
            raise ValueError("No complete secondary rows")
        allarms = {**arms, **others}
        controls = {a: {q: data[q] for q in sorted(paired)} for a, data in allarms.items()}
        sec = {
            "assigned": len(pr["sample"]),
            "complete_paired": len(paired),
            "completed_by_arm": {a: len(v) for a, v in others.items()},
            "methods": agent_table(controls),
            "comparisons": {},
        }
        for a in controls:
            if a == "wide-ppo":
                continue
            sec["comparisons"][a] = {}
            for field in ["read_gold", "grounded"]:

                def lookup_metric(case):
                    return case["repaired"][field] if field == "grounded" else case[field]

                values = lambda k: {q: lookup_metric(r) for q, r in controls[k].items()}
                sec["comparisons"][a][field] = compare(values(a), values("wide-ppo"), groups)
        dump(OUT / "secondary-results.json", sec)
        dump(OUT / "secondary-per-query.json", others)
    return primary


def main():
    rows = read(OUT / "external-queries.json")
    groups = {r["id"]: r["group"] for r in rows}
    file = OUT / "topic-sensitivity-groups.json"
    if not file.exists():
        dump(file, topics(rows, read(RUN / "encode-queries.json"), np.load(RUN / "queries-vectors.npy")))
    topic = read(file)
    if "--topics" in sys.argv:
        return
    primary = score_retrieval(rows, groups, topic)
    if "--retrieval" in sys.argv:
        return
    primary["A1"] = score_agents(rows, groups, topic, "--secondary" in sys.argv)
    holm(primary)
    dump(OUT / "primary-results.json", primary)


if __name__ == "__main__":
    main()
