"""Verify the archived graph episodes against the local frozen corpus."""

from pathlib import Path
import collections
import hashlib
import io
import json
import tarfile
import pandas as pd
import torch


def verify_training_rewards(out, train):
    positives = {r["query"]: set(r["positive_papers"]) for r in train}
    totals = collections.Counter()
    by_update = {}
    archive = out / "graph-training-experience.tar.gz"
    expected = json.loads((out / "experience-archive.json").read_text())
    with archive.open("rb") as stream:
        assert hashlib.file_digest(stream, "sha256").hexdigest() == expected["sha256"]
    with tarfile.open(archive) as source:
        # Entries are retained in order, so archive reads are sequential.
        for member in source:
            path = Path(member.name)
            update = int(path.parts[0].removeprefix("adapt-"))
            c = by_update.setdefault(update, collections.Counter())
            trajectory = out / path.with_suffix("")
            trace = json.loads((trajectory / "trace.json").read_text())
            report = json.loads((trajectory / "assessment.json").read_text())
            decisions = torch.load(io.BytesIO(source.extractfile(member).read()), weights_only=True)
            first_target = True
            for i, (s, d) in enumerate(zip(trace["steps"], decisions, strict=True)):
                assert s["picked"] == s["shortlist"][d["action"]]["id"] and d["features"].shape[-1] == 398
                target = first_target and s["picked"] in positives[trace["query"]]
                first_target = first_target and not target
                bonus = 2 * int(i == len(decisions) - 1 and report["passed"])
                assert abs(d["reward"] - (s["reward"] + int(target) + bonus)) < 1e-6
                c.update(
                    read_decisions=1,
                    zero_combined_reward=int(d["reward"] == 0),
                    read_gain_total=s["reward"],
                    first_target_bonus_total=int(target),
                    terminal_bonus_total=bonus,
                )
            c.update(
                episodes=1,
                target_offered=report["clicked_source_offered"],
                target_read=report["clicked_source_read"],
            )
    for c in by_update.values():
        totals.update(c)
    assert totals["episodes"] == expected["episodes"] == 576
    result = {
        "totals": totals,
        "per_update": by_update,
        "verification": "Every stored optimizer reward matches the sum of scoped information gain, first clicked-source bonus and terminal pass bonus in its trajectory.",
    }
    (out / "reward-audit.json").write_text(json.dumps(result, indent=2) + "\n")


def main():
    o = Path("agent_outputs/scaled-selector-20261209")
    pdrows = pd.read_parquet(
        "data/processed_50k/papers.parquet", columns=["openalex_id", "abstract", "year"]
    ).set_index("openalex_id")
    qs = json.load(open(o / "agent-queries.json"))
    train = json.load(open(o / "graph-train.json"))
    vqs = [
        v for v in json.load(open("data_examples/research_overnight_20261209.json")) if v["split"] == "val"
    ]
    assert len(set(x["query"] for x in qs)) == 20 and len(set(x["family"] for x in qs)) == 10
    assert not {x["query"] for x in train + vqs} & {x["query"] for x in qs}
    cr = collections.defaultdict(collections.Counter)
    seen = collections.defaultdict(set)
    training_by_seed = collections.defaultdict(set)
    evidence_rewards = collections.Counter()
    covered = set()
    phases = [*(f"adapt-{i}" for i in range(1, 7)), "val", "test"]
    if (o / "graph-secondary-test.json").exists():
        phases.append("secondary-test")
    for phase in phases:
        for f in (o / phase).glob("*/*/trace.json"):
            t = json.load(open(f))
            a = json.load(open(f.with_name("assessment.json")))
            family = a["family"]
            s = t["steps"]
            budget = t["read_budget"]
            part = "train" if phase.startswith("adapt-") else phase
            assert (
                t["query"] == a["query"]
                and t["seed"] == a["seed"]
                and t["corpus_size"] == 50000
                and t["cutoff"] == 2024
                and len(s) <= budget
            )
            assert t["training"] == (part == "train") and budget == (6 if t["training"] else 20)
            assert len(set(e["picked"] for e in s)) == len(s) and not a["integrity_errors"]
            assert all(
                e["picked"] in [item["id"] for item in e["shortlist"]]
                and pdrows.at[e["picked"], "year"] <= 2024
                for e in s
            )
            if part in ("test", "secondary-test"):
                assert qs[a["index"]]["query"] == t["query"] and qs[a["index"]]["family"] == family
                covered.update(e["picked"] for e in s)
            b = {e["evidence_id"]: e for e in t["evidence"]}
            for e in t["evidence"]:
                abstract = pdrows.at[e["paper_id"], "abstract"]
                assert (
                    abstract[e["start"] : e["end"]] == e["excerpt"]
                    and hashlib.sha256(abstract.encode()).hexdigest() == e["abstract_sha256"]
                )
            for chosen in a["released_answer"]["findings"]:
                assert chosen in t["answer"]["findings"]
                g = next(g for g in a["finding_grades"] if g["text"] == chosen["text"] and g["direct"])
                assert g["witness"] and any(g["witness"] in b[k]["excerpt"] for k in chosen["refs"])
            assert a["passed"] == bool(a["released_findings"] and a["plausible_read_fraction"] >= 0.75)
            if t["training"]:
                assert t["query"] not in training_by_seed[a["seed"]]
                training_by_seed[a["seed"]].add(t["query"])
                evidence_rewards.update(int(step["reward"]) for step in s)
            index = (phase, a["arm"], a["seed"], a["index"])
            assert index not in seen[part]
            seen[part].add(index)
            cr[part].update(
                episodes=1,
                reads=len(s),
                bank_spans=len(b),
                full_budget=int(len(s) == budget),
                source_errors=0,
                direct=int(a["has_direct_finding"]),
                passes=int(a["passed"]),
                clicked_offered=int(a.get("clicked_source_offered", False)),
                clicked_read=int(a.get("clicked_source_read", False)),
            )
    assert [cr[key]["episodes"] for key in ("train", "val", "test")] == [576, 60, 160]
    if "secondary-test" in phases:
        assert cr["secondary-test"]["episodes"] == 60
    assert (
        all(v == {x["query"] for x in train} for v in training_by_seed.values())
        and len(training_by_seed) == 3
    )
    receipt = {
        "counts": {k: dict(v) for k, v in cr.items()},
        "unique_heldout_papers_read": len(covered),
        "adaptation_unique_queries_per_seed": {k: len(v) for k, v in training_by_seed.items()},
        "research_questions": len(qs),
        "research_test_families": 10,
        "training_per_read_evidence_grades": dict(sorted(evidence_rewards.items())),
        "source_check": "All archive hashes, offsets and released witnesses verified against local frozen paper abstracts.",
    }
    (o / "verification.json").write_text(json.dumps(receipt, indent=2) + "\n")
    if (o / "experience-archive.json").is_file():
        verify_training_rewards(o, train)
    print(receipt)


if __name__ == "__main__":
    main()
