"""Freeze the sequential PPO follow-up and its untouched end-to-end question groups."""

import hashlib
import json
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "agent_outputs/confirmatory-20261209"


def read(p):
    return json.loads(p.read_text())


def h(t):
    return hashlib.sha256(t.encode()).hexdigest()


def main():
    doc = dict(
        design="Follow-up to the registered fixed-slate PPO result. Train on-policy on the actual eight-read native graph environment with the same frozen Qwen planner, reader and wide 50-candidate GraphSAGE route. Each new observation includes the adaptive gap, actual read history and remaining budget. Start from each of the three original wide PPO weights. Other model parameters outside the selector remain frozen.",
        train="Six sequential updates per seed; each update draws 64 different native training questions without replacement. Assign distinct questions to the three seeds for 1,152 unique training sessions in total. A sampled paper earns 0.25 times the existing scoped 0–2 evidence gain and an additional 1 the first time a labeled clicked source is opened. The controller adds the click bonus after the picks return. The actor and Qwen never receive target IDs. Retain the six completed updates, with no checkpoint selection.",
        optimization="Repository PPO with generalized advantage estimation (gamma 1, lambda .95), clipping .2, value coefficient .5, entropy .01, gradient norm .5, 3 passes, batch 64. Adam, shared title head .0001, eight context features .01. Compare final update 6 with its identical seed-specific initialization. Record behavior log-probability checks and source/reward coverage per update.",
        development="64 fixed native development questions × three seeds × two policies. Greedy selection, equal eight-read budget. Development scores never trigger model selection.",
        test="One deterministic representative from each of the 236 LitSearch gold-source groups excluded from the first 240 agent questions. The earlier static rankings included these queries. No prior adaptive trajectories exist for these groups. Pair initial vs final policy on exactly the same query, checkpoint-seed assignment and budget. Primary endpoint is opening any labeled source in eight reads; existing evidence-first source-grounded answer is secondary. Keep the legacy grader for comparability.",
        inference="Equal-weight source groups. One prespecified two-sided paired sign-flip test, 20,000 bootstrap resamples with 95% interval, wins/losses/ties; same 5-point practical margin. Do not claim equivalence unless uncertainty supports it. Report every seed and confirmatory/sensitivity panels separately. Zero significance-based stopping. Same original time and budget cutoff. Technical retries only.",
        counts=dict(train_sessions=1152, development_sessions=384, test_sessions=472),
    )
    p = OUT / "online-protocol.json"
    if p.exists() and read(p) != doc:
        raise ValueError("Changed sequential protocol")
    p.write_text(json.dumps(doc, indent=2) + "\n")
    rows = read(OUT / "native-source-queries.json")
    tr = sorted((r for r in rows if r["split"] == "train"), key=lambda r: h("online-train-224|" + r["id"]))[
        :1152
    ]
    val = sorted((r for r in rows if r["split"] == "val"), key=lambda r: h("online-dev-224|" + r["id"]))[
        :64
    ]
    excluded = {r["group"] for r in read(OUT / "full-agent-manifest.json")}
    groups = defaultdict(list)
    for r in read(OUT / "external-queries.json"):
        if r["group"] not in excluded:
            groups[r["group"]].append(r)
    test = sorted(
        [min(g, key=lambda r: h("rep-224|" + r["id"])) for g in groups.values()],
        key=lambda r: h("online-test-224|" + r["group"]),
    )
    assert len(tr) == 1152 and len(val) == 64 and len(test) == 236
    manifest = dict(
        train=[dict(id=r["id"], seed=(i // 64) % 3, update=i // 192 + 1) for i, r in enumerate(tr)],
        development=[r["id"] for r in val],
        test=[dict(id=r["id"], seed=i % 3) for i, r in enumerate(test)],
    )
    (OUT / "online-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
