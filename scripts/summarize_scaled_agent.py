"""Paired uncertainty estimates for the scientific-search test and the full agent test."""

import json
from pathlib import Path

import numpy as np

OUT = Path("agent_outputs/scaled-selector-20261209")


def paired(a, b):
    delta = np.asarray(a) - np.asarray(b)
    rng = np.random.default_rng(224)
    sampling = delta[rng.integers(0, len(delta), (20000, len(delta)))].mean(axis=1)
    return {
        "difference": float(delta.mean()),
        "interval95": [float(x) for x in np.quantile(sampling, [0.025, 0.975])],
    }


def main():
    search = json.loads((OUT / "search-test.json").read_text())
    personal = {}
    totals = {}
    areas = {}
    for phase in ("prior", "supervised", "ppo"):
        arm = [r for r in search if r["phase"] == phase]
        personal[phase] = {}
        assert all(
            [v["query_hash"] for v in r["per_query"]] == [v["query_hash"] for v in search[0]["per_query"]]
            for r in arm
        )
        for metric in ("ndcg3", "hit1"):
            personal[phase][metric] = np.mean([[v[metric] for v in r["per_query"]] for r in arm], axis=0)
        totals[phase] = {k: float(a.mean()) for k, a in personal[phase].items()}
        areas[phase] = {}
        for domain in sorted({v["domain"] for v in arm[0]["per_query"]}):
            mask = np.array([v["domain"] == domain for v in arm[0]["per_query"]])
            areas[phase][domain] = {
                "n": int(mask.sum()),
                **{k: float(a[mask].mean()) for k, a in personal[phase].items()},
            }
    out = {
        "scientific_search": {
            "test_queries": len(search[0]["per_query"]),
            "means": totals,
            "by_domain": areas,
            "paired_query_bootstrap": {
                f"{a}_minus_{b}": {k: paired(personal[a][k], personal[b][k]) for k in ("ndcg3", "hit1")}
                for a, b in [("supervised", "prior"), ("ppo", "prior"), ("ppo", "supervised")]
            },
        }
    }
    if (OUT / "graph-test.json").is_file():
        raw = json.loads((OUT / "graph-test.json").read_text())
        selected = json.loads((OUT / "graph-selection.json").read_text())["selected"]
        byq = {}
        byfamily = {}
        allfamilies = sorted({q["family"] for q in json.loads((OUT / "agent-queries.json").read_text())})
        for arm in raw:
            byq[arm] = []
            for i in range(20):
                files = sorted((OUT / "test").glob(f"{arm}-s*/q{i:03}/assessment.json"))
                rows = [json.loads(f.read_text()) for f in files]
                assert len(rows) == (1 if arm in ("ranked", "prior") else 3)
                byq[arm].append(
                    {"family": rows[0]["family"], "passed": float(np.mean([r["passed"] for r in rows]))}
                )
            byfamily[arm] = [
                np.mean([q["passed"] for q in byq[arm] if q["family"] == f]) for f in allfamilies
            ]
        out["agent"] = {
            "validation_selected": selected,
            "heldout": raw,
            "per_query_pass": byq,
            "paired_family_bootstrap": {
                f"{selected}_minus_{arm}": paired(byfamily[selected], byfamily[arm])
                for arm in ("ranked", "prior", "supervised")
            },
        }
        secondary_path = OUT / "graph-secondary-test.json"
        if secondary_path.exists():
            extra = json.loads(secondary_path.read_text())
            remaining = next(iter(extra))
            assert {selected, remaining} == {"ppo", "graph-u6"}
            second = {family: [] for family in allfamilies}
            for i in range(20):
                files = sorted((OUT / "secondary-test").glob(f"{remaining}-s*/q{i:03}/assessment.json"))
                rows = [json.loads(f.read_text()) for f in files]
                assert len(rows) == 3
                second[rows[0]["family"]].append(np.mean([r["passed"] for r in rows]))
            means = {selected: byfamily[selected], remaining: [np.mean(second[f]) for f in allfamilies]}
            out["additional_ppo_stage_comparison"] = {
                "heldout": {selected: raw[selected], **extra},
                "graph_adapted_minus_search_ppo": paired(means["graph-u6"], means["ppo"]),
            }
    (OUT / "comparison.json").write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    main()
