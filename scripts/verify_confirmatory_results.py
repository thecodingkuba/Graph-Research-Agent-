"""Recompute primary endpoints directly from frozen rankings and audit read/label alignment."""

from collections import defaultdict
import gzip
from hashlib import sha256
import json
from math import isclose
from pathlib import Path
from statistics import mean
import sys


def verify_published(root):
    """Recompute headline endpoints and deployment checkpoint assignments from the public artifacts."""
    def get(name):
        path = root / name
        with (gzip.open(path, "rt") if path.suffix == ".gz" else path.open()) as f:
            return json.load(f)

    queries = get("external-queries.json")
    predictions = get("wide-predictions.json.gz")
    primary = get("primary-results.json")
    gold = {q["id"]: set(q["gold"]) for q in queries}
    assert set(predictions) == set(gold) and len(queries) == 524
    components = defaultdict(lambda: defaultdict(list))
    for q in queries:
        for arm in ("ppo", "supervised", "fused-sage"):
            ranks = predictions[q["id"]]
            keys = [arm] if arm == "fused-sage" else [f"{arm}-s{s}" for s in range(3)]
            hit = mean(bool(gold[q["id"]].intersection(ranks[k][:8])) for k in keys)
            components[arm][q["group"]].append(hit)
    for k, left, right in (("R1", "ppo", "supervised"), ("R2", "supervised", "fused-sage")):
        assert len(components[left]) == 476
        for side, arm in (("left", left), ("right", right)):
            assert isclose(mean(map(mean, components[arm].values())), primary[k][side])

    seen = set()
    outcomes = defaultdict(dict)
    with gzip.open(root / "agent-trajectories.jsonl.gz", "rt") as f:
        for line in f:
            b = json.loads(line)
            assert b["id"] not in seen
            seen.add(b["id"])
            if b["arm"] not in ("wide-ppo", "ranked"):
                continue
            grade, bank = (("alternate_grade", "writer_evidence") if b["arm"] == "wide-ppo"
                           else ("original_grade", "original_evidence"))
            sources = {e["evidence_id"]: e["paper_id"] for e in b[bank]}
            refs = {sources[i] for claim in b[grade]["finding_refs"] for i in claim}
            q = b["query_id"]
            outcomes[b["arm"]][q] = bool(b[grade]["passed"] and gold[q] & refs)
    assert len(seen) == 1056
    assert outcomes["wide-ppo"].keys() == outcomes["ranked"].keys() and len(outcomes["ranked"]) == 240
    for side, arm in (("left", "wide-ppo"), ("right", "ranked")):
        assert isclose(mean(outcomes[arm].values()), primary["A1"][side])

    online = get("online-results.json")
    seeds = {q["id"]: q["seed"] for q in get("online-manifest.json")["test"]}
    assert not seeds.keys() & outcomes["ranked"].keys()
    sources_read = defaultdict(dict)
    hashes = {
        (arm, seed): sha256((root / "checkpoints" / f"{name}-s{seed}.pt").read_bytes()).hexdigest()
        for arm, name in (("wide-initial", "ppo"), ("wide-online", "online-ppo")) for seed in range(3)
    }
    episodes = set()
    with gzip.open(root / "online-trajectories.jsonl.gz", "rt") as f:
        for line in f:
            b = json.loads(line)
            assert b["id"] not in episodes
            episodes.add(b["id"])
            if b["scope"] != "external-test":
                continue
            q, arm = b["query_id"], b["arm"]
            assert b["seed"] == seeds[q] and b["weight_sha256"] == hashes[(arm, seeds[q])]
            reads = [r["picked"] for r in b["reads"]]
            assert len(set(reads)) == len(reads) <= 8 and q not in sources_read[arm]
            sources_read[arm][q] = next((i for i, paper in enumerate(reads, 1) if paper in gold[q]), 9)
    assert len(episodes) == 2008
    for arm in ("wide-online", "wide-initial"):
        assert sources_read[arm].keys() == seeds.keys() and len(seeds) == 236
        by_read = [sum(pos <= i for pos in sources_read[arm].values()) for i in range(1, 9)]
        assert by_read == online["source_found_by_read"][arm]
        assert by_read[-1] == online["test"][arm]["read_gold"]
    reader = get("fulltext-per-query.json.gz")
    f = get("fulltext-results.json")["primary"]
    assert len(reader) == f["queries"]
    for side, arm in (("left", "expanded"), ("right", "abstract")):
        papers = defaultdict(list)
        for row in reader.values():
            papers[row["paper"]].append(row[arm]["f1"])
        assert len(papers) == f["groups"] and isclose(mean(map(mean, papers.values())), f[side])
    print(f"Verified 524 rankings, {len(seen) + len(episodes):,} unique trajectories, six policy "
          f"checkpoint assignments and {len(reader):,} human-reference answer scores.")


def main():
    import numpy as np
    import pandas as pd
    from build_search_training import key
    from cache_confirmatory_slates import OUT, RUN, ROOT, read, dump
    from confirmatory_statistics import compare

    qs = read(OUT / "external-queries.json")
    groups = {r["id"]: r["group"] for r in qs}
    src = pd.read_parquet(
        RUN / "litsearch/papers.parquet", columns=["openalex_id", "title", "year", "abstract"]
    )
    pids = {r.openalex_id: key(r.title or "") for r in src.itertuples()}
    holdout = {
        part: {
            key(d["title"])
            for line in (ROOT / f"runs/scaled_search_20261209/{part}.jsonl").open()
            for d in json.loads(line)["documents"]
        }
        for part in ("val", "test")
    }
    unions = set().union(*holdout.values())
    affected = {r["id"] for r in qs if any(pids[p] in unions for p in r["gold"])}
    overlap = {s: sum(any(pids[p] in names for p in r["gold"]) for r in qs) for s, names in holdout.items()}
    with gzip.open(OUT / "wide-predictions.json.gz", "rt") as fp:
        rankings = json.load(fp)
    direct = {k: {} for k in ("ppo", "supervised", "fused-sage")}
    by = []
    for r in qs:
        uid = r["id"]
        gold = set(r["gold"])
        for phase in direct:
            names = [phase] if phase == "fused-sage" else [f"{phase}-s{s}" for s in range(3)]
            values = [bool(gold.intersection(rankings[uid][n][:8])) for n in names]
            direct[phase][uid] = float(np.mean(values))
            by.append(dict(group=r["group"], uid=uid, phase=phase, value=direct[phase][uid]))
    df = pd.DataFrame(by)
    means = df.groupby(["group", "phase"]).value.mean().groupby("phase").mean()
    result = read(OUT / "primary-results.json")
    for r, a, b in [("R1", "ppo", "supervised"), ("R2", "supervised", "fused-sage")]:
        assert abs(result[r]["left"] - means[a]) < 1e-12 and abs(result[r]["right"] - means[b]) < 1e-12
    old_groups = {groups[q] for q in affected}
    restricted = {
        p: {q: v for q, v in rs.items() if groups[q] not in old_groups} for p, rs in direct.items()
    }
    so = {
        n: compare(restricted[a], restricted[b], groups)
        for n, a, b in [("R1", "ppo", "supervised"), ("R2", "supervised", "fused-sage")]
    }
    cases = read(OUT / "agent-per-query.json")
    reviewed = read(OUT / "full-agent-manifest.json")
    differences = np.array(
        [
            cases["wide-ppo"][r["id"]]["repaired"]["grounded"]
            - cases["ranked"][r["id"]]["original"]["grounded"]
            for r in reviewed
        ]
    )
    assert (int(sum(differences > 0)), int(sum(differences < 0)), int(sum(differences == 0))) == tuple(
        result["A1"][k] for k in ("wins", "losses", "ties")
    )
    assert len(set(groups.values())) == 476 and len({r["group"] for r in reviewed}) == 240
    assert sum(r["reads"] for rs in cases.values() for r in rs.values()) == 3839
    data = read(OUT / "secondary-per-query.json")
    assert {len(v) for v in data.values()} == {96} and len(data) == 6
    assert set(r["group"] for r in reviewed).isdisjoint(
        {groups[r["id"]] for r in read(OUT / "online-manifest.json")["test"]}
    )
    training = read(OUT / "native-source-queries.json")
    summary = {p: [] for p in ("train", "val")}
    for r in training:
        summary[r["split"]].extend(r["gold"])
    assert not set(summary["train"]) & set(summary["val"])
    stats = dict(
        prior_selected_validation_or_test_title_overlap_questions=overlap,
        groups_removed_in_sensitivity=len(old_groups),
        sensitivity_excluding_all_questions_in_affected_groups=so,
        native_gold_disjoint=True,
        paired_endpoints_reproduced=True,
        n_readable_at_cutoff=int((src.abstract.fillna("").str.strip().ne("") & src.year.le(2024)).sum()),
    )
    dump(OUT / "independent-verification.json", stats)


if __name__ == "__main__":
    if "--published" in sys.argv:
        verify_published(Path(__file__).resolve().parents[1] / "agent_outputs/confirmatory-20261209")
    else:
        main()
