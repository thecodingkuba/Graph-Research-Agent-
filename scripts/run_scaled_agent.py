"""Adapt the learned search policies on real paper reads and run matched end-to-end tests."""

import concurrent.futures
from datetime import datetime
import fcntl
import hashlib
import io
import os
import json
from pathlib import Path
import random
import subprocess
import sys
import threading
import time

import pandas as pd
import torch

try:
    import modal
except ImportError:
    import sysconfig
    sys.path.append(sysconfig.get_path("purelib", vars={"base":sys.base_prefix,"platbase":sys.base_prefix}))
    import modal
from modal_ppo_worker import app, check_inputs, collect
from src.research.policy import Decision, ppo_update
from src.research.quality import protocol_digest
from src.research.search_selector import SCHEMA, SearchSelector, from_bundle
from src.research.title_reranker import REVISION
from src.research.session import save_json

ROOT = Path(os.environ.get("GRAPH_SELECTOR_ROOT",Path(__file__).resolve().parents[1]))
OUT = ROOT / "agent_outputs/scaled-selector-20261209"
RUN = ROOT / "runs/scaled_search_20261209"
DEADLINE = datetime.fromisoformat(
    json.loads((OUT / "protocol.json").read_text())["cloud_deadline_local"]
).timestamp()
POLICY = OUT / "checkpoints"


def log(event, **details):
    row = dict(event=event, time=time.time(), **details)
    with (OUT / "events.jsonl").open("a") as f:
        f.write(json.dumps(row) + "\n")
    print(row, flush=True)


def make_jobs(split, phase, seeds, questions, checkpoint, reads, update=0):
    jobs = []
    for seed in seeds:
        path = POLICY / f"{checkpoint}-s{seed}.pt" if phase != "ranked" else None
        sha = hashlib.sha256(path.read_bytes()).hexdigest() if path else None
        for i, r in enumerate(questions):
            uid = f"{split}/{phase}-s{seed}/q{i:03}"
            jobs.append(
                dict(
                    id=uid,
                    kind="evaluate",
                    search_phase="train" if split.startswith("adapt-") else "eval",
                    arm=phase,
                    query=r["query"],
                    seed=seed,
                    action_seed=37_001 * (1 + update) + 1009 * seed + i,
                    reads=reads,
                    index=i,
                    family=r.get("family", r.get("topic")),
                    positive_papers=r.get("positive_papers", []),
                    rerank=False,
                    protocol_sha256=protocol_digest(),
                    checkpoint_sha256=sha,
                )
            )
    return jobs


def save(job, result, abstracts):
    d = OUT / job["id"]
    d.mkdir(parents=True, exist_ok=True)
    state = result["trace"]
    report = result["assessment"]
    training = job["search_phase"] == "train"
    steps = state["steps"]
    if (
        state["query"] != job["query"]
        or state["seed"] != job["seed"]
        or state["training"] != training
        or state["selector"] != ("rank" if job["arm"] == "ranked" else "ppo")
        or state["read_budget"] != job["reads"]
        or state["corpus_size"] != 50000
        or len(steps) > job["reads"]
        or len({s["picked"] for s in steps}) != len(steps)
        or report["integrity_errors"]
    ):
        raise ValueError("Returned graph trajectory failed identity, budget or integrity checks")
    for e in state["evidence"]:
        source = abstracts[e["paper_id"]]
        if (
            source[e["start"] : e["end"]] != e["excerpt"]
            or hashlib.sha256(source.encode()).hexdigest() != e["abstract_sha256"]
        ):
            raise ValueError("Could not verify source offsets")
    evidence = {e["evidence_id"]: e for e in state["evidence"]}
    for finding in report["released_answer"]["findings"]:
        g = next(v for v in report["finding_grades"] if v["text"] == finding["text"] and v["direct"])
        if not g["witness"] or not any(g["witness"] in evidence[k]["excerpt"] for k in finding["refs"]):
            raise ValueError("Unverified finding")
    if training:
        ex = torch.load(io.BytesIO(result["experience"]), weights_only=True)
        if len(ex) != len(steps) or any(
            len(st["shortlist"]) != len(s["features"]) or st["picked"] != st["shortlist"][s["action"]]["id"]
            for s, st in zip(ex, steps, strict=True)
        ):
            raise ValueError("Sampled action mismatch")
        dest = RUN / "experience" / job["id"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_suffix(".tmp")
        tmp.write_bytes(result["experience"])
        tmp.replace(dest.with_suffix(".pt"))
        positives = set(job["positive_papers"])
        report["clicked_source_read"] = bool(result["clicked_source_read"])
        report["clicked_source_offered"] = any(p["id"] in positives for s in steps for p in s["shortlist"])
    save_json(d / "trace.json", state)
    save_json(
        d / "assessment.json",
        dict(
            **report,
            query=job["query"],
            index=job["index"],
            family=job["family"],
            seed=job["seed"],
            arm=job["arm"],
            checkpoint_sha256=job["checkpoint_sha256"],
        ),
    )


def evaluate(jobs, weights, abstracts):
    def complete(j):
        f = OUT / j["id"] / "assessment.json"
        if not f.is_file():
            return False
        old = json.loads(f.read_text())
        if old["checkpoint_sha256"] != j["checkpoint_sha256"] or old["query"] != j["query"]:
            raise RuntimeError("Saved work belongs to different inputs")
        return True

    for attempt in range(3):
        pending = [j for j in jobs if not complete(j)]
        if not pending:
            break

        def run_group(group):
            end = min(time.time() + 430, DEADLINE - 10)
            if end < time.time() + 30:
                raise TimeoutError("Global budget cutoff")
            expected = {j["id"]: j for j in group}
            for result in collect.remote_gen(group, {group[0]["seed"]: weights[group[0]["seed"]]}, end):
                if "job_id" in result:
                    save(expected[result["job_id"]], result, abstracts)
                if "error" in result:
                    log("episode-error", job=result["job"]["id"], error=result["error"][:400])

        groups = []
        for s in sorted({j["seed"] for j in pending}):
            same = [j for j in pending if j["seed"] == s]
            size = 4 if not attempt else 2
            groups.extend(same[i : i + size] for i in range(0, len(same), size))
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            for f in concurrent.futures.as_completed([pool.submit(run_group, g) for g in groups]):
                try:
                    f.result()
                except modal.exception.Error as e:
                    log("remote-error", error=str(e)[:240])
        log(
            "batch",
            arm=jobs[0]["arm"],
            split=jobs[0]["id"].split("/")[0],
            saved=sum(map(complete, jobs)),
            total=len(jobs),
        )
    if not all(map(complete, jobs)):
        raise RuntimeError("Missing graph episodes after retries")
    rows = [json.loads((OUT / j["id"] / "assessment.json").read_text()) for j in jobs]
    return {
        "n": len(rows),
        "passes": sum(r["passed"] for r in rows),
        "direct": sum(r["has_direct_finding"] for r in rows),
        "navigation": sum(r["plausible_read_fraction"] for r in rows) / len(rows),
        "source_errors": sum(bool(r["integrity_errors"]) for r in rows),
    }


def weights(phase, seeds=range(3)):
    return {s: (POLICY / f"{phase}-s{s}.pt").read_bytes() if phase != "ranked" else b"" for s in seeds}


def train(abstracts):
    items = json.loads((OUT / "graph-train.json").read_text())
    random.Random(224).shuffle(items)
    if len(items) != 192 or len({r["query"] for r in items}) != 192:
        raise ValueError("Expected 192 unique adaptation queries")
    for update in range(1, 7):
        phase = "ppo" if update == 1 else f"graph-u{update - 1}"
        jobs = make_jobs(
            f"adapt-{update}", "ppo", range(3), items[(update - 1) * 32 : update * 32], phase, 6, update
        )
        evaluate(jobs, weights(phase), abstracts)
        for seed in range(3):
            output = POLICY / f"graph-u{update}-s{seed}.pt"
            meta = RUN / f"optimizer-u{update}-s{seed}.pt"
            if output.exists() and meta.exists():
                continue
            b = torch.load(POLICY / f"{phase}-s{seed}.pt", weights_only=True)
            actor = from_bundle(b, graph=True)
            context = [actor.context_actor, actor.context_critic]
            pretrained = [v for k, v in actor.named_parameters() if not k.startswith("context_")]
            opt = torch.optim.Adam([{"params": pretrained}, {"params": context, "lr": 0.01}], lr=0.00005)
            if update > 1:
                opt.load_state_dict(
                    torch.load(RUN / f"optimizer-u{update - 1}-s{seed}.pt", weights_only=True)
                )
            episodes = []
            for j in jobs:
                if j["seed"] != seed:
                    continue
                eps = torch.load((RUN / "experience" / j["id"]).with_suffix(".pt"), weights_only=True)
                for step in eps:
                    with torch.no_grad():
                        dist, _ = actor(step["features"])
                        actual = float(dist.log_prob(torch.tensor(step["action"])))
                    if abs(actual - step["log_prob"]) > 0.003:
                        raise ValueError("Stale PPO behavior distribution")
                episodes.append([Decision(**s) for s in eps])
            torch.manual_seed(1729 + 1009 * seed + update)
            result = ppo_update(actor, opt, episodes, passes=2, batch_size=64)
            b.update(
                model=actor.state_dict(),
                phase=f"graph-u{update}",
                graph_update=update,
                training_queries=sorted(set(b.get("training_queries", [])) | {r["query"] for r in items}),
                families=sorted(set(b.get("families", [])) | {r["topic"] for r in items}),
            )
            torch.save(b, output)
            torch.save(opt.state_dict(), meta)
            log("optimizer", seed=seed, update=update, **result)


def finish_experiment(abstracts):
    train(abstracts)
    val = [
        r
        for r in json.loads((ROOT / "data_examples/research_overnight_20261209.json").read_text())
        if r["split"] == "val"
    ]
    hold = json.loads((OUT / "agent-queries.json").read_text())
    val_results = {}
    for phase in ("ppo", "graph-u6"):
        val_results[phase] = evaluate(
            make_jobs("val", phase, range(3), val, phase, 20), weights(phase), abstracts
        )
    selected = max(
        val_results,
        key=lambda p: (
            val_results[p]["passes"],
            val_results[p]["direct"],
            val_results[p]["navigation"],
        ),
    )
    save_json(OUT / "graph-selection.json", dict(selected=selected, validation=val_results))
    result = {}
    for phase, seeds in [
        ("ranked", [0]),
        ("prior", [0]),
        ("supervised", range(3)),
        (selected, range(3)),
    ]:
        result[phase] = evaluate(
            make_jobs("test", phase, seeds, hold, phase, 20), weights(phase, seeds), abstracts
        )
    save_json(OUT / "graph-test.json", result)
    log("complete", selected=selected, results=result)


def main():
    torch.set_num_threads(3)
    if time.time() > DEADLINE - 600:
        raise RuntimeError("Insufficient reserved time")
    p = pd.read_parquet(ROOT / "data/processed_50k/papers.parquet", columns=["openalex_id", "abstract"])
    abstracts = dict(zip(p.openalex_id, p.abstract, strict=True))
    from run_bounded_research import stage_assessment_models
    extra = stage_assessment_models()
    with app.run():
        log("app-started", app_id=app.app_id)
        kill = threading.Timer(
            max(1, DEADLINE - time.time()),
            subprocess.run,
            args=(["modal", "app", "stop", "--yes", app.app_id],),
            kwargs={"timeout": 30, "check": False},
        )
        kill.daemon = True
        kill.start()
        try:
            inputs = check_inputs.remote(extra)
            if inputs["papers"] != 50000 or inputs["protocol_sha256"] != protocol_digest():
                raise ValueError("Cloud inputs changed")
            smoke = POLICY / "smoke-s0.pt"
            POLICY.mkdir(parents=True, exist_ok=True)
            if not smoke.is_file():
                torch.manual_seed(224)
                torch.save(
                    {
                        "schema": SCHEMA,
                        "encoder_revision": REVISION,
                        "model": SearchSelector().state_dict(),
                        "phase": "smoke",
                    },
                    smoke,
                )
            old = json.loads((ROOT / "data_examples/research_overnight_20261209.json").read_text())
            development = [next(q for q in old if q["split"] == "train")]
            evaluate(
                make_jobs("adapt-smoke", "ppo", [0], development, "smoke", 2),
                weights("smoke", [0]),
                abstracts,
            )
            while not (OUT / "search-test.json").is_file():
                if time.time() > DEADLINE - 3600:
                    raise TimeoutError("Budget reserve for downstream assessments")
                time.sleep(5)
            finish_experiment(abstracts)
        finally:
            kill.cancel()


if __name__ == "__main__":
    with (RUN / ".graph.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        main()
