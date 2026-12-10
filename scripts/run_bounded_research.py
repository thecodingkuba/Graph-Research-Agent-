"""Continue the frozen PPO experiment and compare selected agents under an absolute time and spend cap."""

import concurrent.futures
import fcntl
import hashlib
import json
import os
import signal
import subprocess
import sys
import sysconfig
import threading
import time
from datetime import datetime
from pathlib import Path

import pandas as pd
import torch
from time_modal_ppo import (
    MANIFEST,
    ROOT,
    RUN,
    jobs_for_round,
    load,
    logrow,
    phase,
    seed_dir,
    updated_weights,
    weight_bytes,
)

from src.research.quality import protocol_digest
from src.research.session import save_json

try:
    import modal
except ImportError:
    sys.path.append(
        sysconfig.get_path("purelib", vars={"base": sys.base_prefix, "platbase": sys.base_prefix})
    )
    import modal

from modal_ppo_worker import app, check_inputs, collect, stage_inputs

OUT = RUN / "bounded-run"
RULES = json.loads((OUT / "protocol.json").read_text())
DEADLINE = datetime.fromisoformat(RULES["cloud_cutoff_local"]).timestamp()
EVENTS = OUT / "events.jsonl"
SEEDS = tuple(RULES["seeds"])
RECORDS = json.loads(MANIFEST.read_text())


RUBRIC = hashlib.sha256(
    b"".join(
        (ROOT / "src/research" / name).read_bytes()
        for name in ("trajectory_assessment.py", "answerability.py", "quality.py", "review_navigation.py")
    )
).hexdigest()


def scored(job):
    path = OUT / job["id"] / "assessment.json"
    return path.is_file() and json.loads(path.read_text()).get("rubric_sha256") == RUBRIC


def event(name, **fields):
    logrow(EVENTS, event=name, rubric_sha256=RUBRIC, **fields)


def checkpoint(seed, update):
    return seed_dir(seed) / f"update-{update}/selector.pt"


def finished(seed):
    return len(json.loads((seed_dir(seed) / "history.json").read_text()))


def commit_round(update):
    pending = [s for s in SEEDS if finished(s) < update]
    if not pending:
        return
    # During the few seconds the reference trainers write, the original supervisor must not
    # start a second writer. Its already-running child is left alone.
    listing = subprocess.check_output(["ps", "-axo", "pid=,command="], text=True).splitlines()
    runners = [
        int(line.split()[0])
        for line in listing
        if line.rstrip().endswith("/overnight-20261209/runner.py")
        and "/Python " in line
        and "/caffeinate " not in line
    ]
    if len(runners) > 1:
        raise RuntimeError("Ambiguous local supervisor")
    if runners:
        os.kill(runners[0], signal.SIGSTOP)
    try:
        for seed in pending:
            d = seed_dir(seed)
            folder = d / f"update-{update}"
            for name, count in (("train", 32), ("val", 10)):
                file = "experience.pt" if name == "train" else "coverage.json"
                if (
                    not all((folder / f"{name}-{i}" / file).is_file() for i in range(count))
                    and finished(seed) < update
                ):
                    raise RuntimeError(f"Missing {name} data for seed {seed} update {update}")
            if finished(seed) >= update:
                continue
            args = [
                sys.executable,
                "-u",
                "scripts/train_research_policy.py",
                str(MANIFEST.relative_to(ROOT)),
                "--out",
                str(d.relative_to(ROOT)),
                "--resume",
                "--seed",
                str(seed),
                "--through-update",
                str(update),
                "--updates",
                "50",
                "--episodes",
                "32",
                "--reads",
                "20",
            ]
            active = subprocess.check_output(["ps", "-axo", "command="], text=True).splitlines()
            if any(
                " -u scripts/train_research_policy.py " in a and f"--out {d.relative_to(ROOT)} " in a
                for a in active
            ):
                until = min(time.time() + 200, DEADLINE)
                while finished(seed) < update and time.time() < until:
                    time.sleep(2)
            else:
                env = dict(
                    os.environ,
                    HF_HUB_OFFLINE="1",
                    TOKENIZERS_PARALLELISM="false",
                    RESEARCH_RETRIEVAL="grounded-v7",
                    RESEARCH_REWARD_PROTOCOL="scoped-v2",
                    RESEARCH_LLM_URL="http://127.0.0.1:1/v1",
                )
                with (OUT / "trainer.log").open("a") as fp:
                    subprocess.run(args, cwd=ROOT, env=env, stdout=fp, stderr=fp, timeout=160, check=True)
            if finished(seed) < update:
                raise RuntimeError("Reference trainer did not finalize its update")
            weight = hashlib.sha256(weight_bytes(load(checkpoint(seed, update))["model"])).hexdigest()
            for path in folder.glob("val-*/modal-provenance.json"):
                if json.loads(path.read_text())["weight_archive_sha256"] != weight:
                    raise ValueError("Validation used different weights than the saved selector")
            event("checkpoint", update=update, seed=seed)
    finally:
        if runners:
            os.kill(runners[0], signal.SIGCONT)


def train_round(update, abstracts):
    for repeat in range(3):
        if time.time() > DEADLINE - 1200:
            return False
        snapshots, jobs, val, weights = jobs_for_round()
        active = {s for s, b in snapshots.items() if len(b["history"]) == update - 1}
        todo = [j for j in jobs if j["seed"] in active]
        if todo:
            phase(collect, todo, weights, abstracts, min(DEADLINE, time.time() + 590), EVENTS, app.app_id)
        post = {s: updated_weights(s, snapshots[s]) for s in active}
        post = {s: b for s, b in post.items() if b is not None}
        check = [j for j in val if j["seed"] in post]
        if check:
            phase(collect, check, post, abstracts, min(DEADLINE, time.time() + 590), EVENTS, app.app_id)
        if all(
            finished(s) >= update
            or all((seed_dir(s) / f"update-{update}/val-{i}/coverage.json").exists() for i in range(10))
            for s in SEEDS
        ):
            commit_round(update)
            return True
        event("retry_missing_training", update=update, attempt=repeat + 1)
    raise RuntimeError("Training has incomplete trajectories after retries")


def control_jobs():
    from src.research.trajectory_assessment import CONTROL_CASES

    cases = list(CONTROL_CASES)
    regression = json.loads((OUT / "validation-regression.json").read_text())
    cases.append(tuple(regression[k] for k in ("query", "title", "excerpt", "finding", "expected")))
    return [
        {
            "id": f"controls/c{i}",
            "kind": "control",
            "seed": 0,
            "query": q,
            "title": t,
            "excerpt": e,
            "finding": f,
            "expected": v,
            "protocol_sha256": protocol_digest(),
        }
        for i, (q, t, e, f, v) in enumerate(cases)
    ]


def eval_jobs(split, update, arm, rerank):
    result = []
    rows = [r for r in RECORDS if r["split"] == split]
    for seed in SEEDS if arm == "ppo" else (0,):
        for i, r in enumerate(rows):
            cfg = f"{arm}-u{update if arm == 'ppo' else 0}-s{seed}-{'titles' if rerank else 'ordinary'}"
            job = {
                "id": f"{split}/{cfg}/q{i:02}",
                "kind": "evaluate",
                "split": split,
                "arm": arm,
                "rerank": rerank,
                "seed": seed,
                "update": update,
                "query": r["query"],
                "family": r["family"],
                "index": i,
                "protocol_sha256": protocol_digest(),
            }
            if split == "val" and arm == "ppo" and not rerank:
                job["trace"] = json.loads(
                    (seed_dir(seed) / f"update-{update}/val-{i}/trace.json").read_text()
                )
            result.append(job)
    return result


def save_eval(job, result, weights, abstracts):
    if result["job_id"] != job["id"]:
        raise ValueError("Job ID mismatch")
    folder = OUT / job["id"]
    folder.mkdir(parents=True, exist_ok=True)
    if job["kind"] == "control":
        save_json(
            folder / "assessment.json",
            {"grade": result["grade"], "expected": job["expected"], "rubric_sha256": RUBRIC},
        )
        return
    trace = result["trace"]
    if (
        trace["query"] != job["query"]
        or trace["seed"] != job["seed"]
        or trace["method"] != "gnn"
        or trace["training"]
        or trace["corpus_size"] != 50000
        or trace["selector"] != ("rank" if job["arm"] == "ranked" else "ppo")
        or len(trace["steps"]) > 20
        or len({s["picked"] for s in trace["steps"]}) != len(trace["steps"])
    ):
        raise ValueError("Returned evaluation identity or read budget mismatch")
    if job.get("trace") and trace != job["trace"]:
        raise ValueError("Scoring altered a saved trajectory")
    for span in trace["evidence"]:
        abstract = abstracts[span["paper_id"]]
        if (
            hashlib.sha256(abstract.encode()).hexdigest() != span["abstract_sha256"]
            or abstract[span["start"] : span["end"]] != span["excerpt"]
        ):
            raise ValueError("Source span failed to reproduce")
    report = result["assessment"]
    source = {e["evidence_id"]: e for e in trace["evidence"]}
    for finding in report["released_answer"]["findings"]:
        grade = next(g for g in report["finding_grades"] if g["text"] == finding["text"] and g["direct"])
        if not grade["witness"] or not any(grade["witness"] in source[i]["excerpt"] for i in finding["refs"]):
            raise ValueError("Released finding lacks its exact witness")
    save_json(folder / "trace.json", trace)
    save_json(
        folder / "assessment.json",
        dict(
            **report,
            rubric_sha256=RUBRIC,
            seed=job["seed"],
            family=job["family"],
            query=job["query"],
            index=job["index"],
            arm=job["arm"],
            rerank=job["rerank"],
            update=job["update"],
            weight_sha256=hashlib.sha256(weights[job["seed"]]).hexdigest() if job["arm"] == "ppo" else None,
        ),
    )


def evaluate(jobs, weights, abstracts):
    for attempt in range(3):
        pending = [j for j in jobs if not scored(j)]
        if not pending:
            return
        if time.time() > DEADLINE - 45:
            raise TimeoutError("Overall cloud deadline")
        # Loading several seed caches and eight concurrent scorers can exceed 8 GiB.
        # Use at most two concurrent trajectories per GPU and one seed cache per call.
        batches = []
        for seed in sorted({job["seed"] for job in pending}):
            matching = [j for j in pending if j["seed"] == seed]
            batches.extend(matching[i : i + 16] for i in range(0, len(matching), 16))
        for batch in batches:
            deadline = min(DEADLINE, time.time() + 585)
            groups = [batch[i :: min(8, len(batch))] for i in range(min(8, len(batch)))]

            def run_group(group, deadline):
                expected = {j["id"]: j for j in group}
                for result in collect.remote_gen(
                    group, {s: weights[s] for s in {j["seed"] for j in group}}, deadline
                ):
                    if "job_id" in result:
                        save_eval(expected[result["job_id"]], result, weights, abstracts)
                    elif "error" in result:
                        event(
                            "evaluation_error",
                            job=result.get("job", {}).get("id"),
                            error=result["error"][:400],
                        )

            with concurrent.futures.ThreadPoolExecutor(len(groups)) as pool:
                futures = [pool.submit(run_group, g, deadline) for g in groups]
                for future in concurrent.futures.as_completed(futures):
                    try:
                        future.result()
                    except (modal.exception.Error, TimeoutError) as err:
                        event("remote_evaluation_error", error=str(err)[:400])
            event(
                "assessment_batch",
                planned=len(jobs),
                saved=sum(scored(j) for j in jobs),
            )
    if any(not scored(j) for j in jobs):
        raise RuntimeError("Incomplete quality assessments")


def stats(jobs):
    rows = [json.loads((OUT / j["id"] / "assessment.json").read_text()) for j in jobs]
    return {
        "n": len(rows),
        "passed": sum(r["passed"] for r in rows),
        "direct": sum(r["has_direct_finding"] for r in rows),
        "navigation": sum(r["plausible_read_fraction"] for r in rows) / len(rows),
        "errors": sum(bool(r["integrity_errors"]) for r in rows),
        "released": sum(r["released_findings"] for r in rows),
    }


def weights_for(update):
    return {s: weight_bytes(load(checkpoint(s, update))["model"]) for s in SEEDS}


def stage_assessment_models():
    from huggingface_hub import snapshot_download

    stage_inputs()
    volume = modal.Volume.from_name("graph-agent-20261209-inputs")
    present = {e.path for e in volume.listdir("/", recursive=True)}
    expected = {}
    upload = []
    for receipt, subdir in (("reranker.json", "title-reranker"), ("answerability.json", "answerability")):
        meta = json.loads((OUT / receipt).read_text())
        directory = Path.home() / ".cache/graph-research-agent" / subdir
        if any(not (directory / name).exists() for name in meta["sha256"]):
            snapshot_download(
                meta["model"],
                revision=meta["revision"],
                allow_patterns=list(meta["sha256"]),
                local_dir=directory,
            )
        for name, digest in meta["sha256"].items():
            local = directory / name
            remote = f"{subdir}/{name}"
            expected["/inputs/" + remote] = digest
            if remote not in present:
                with local.open("rb") as fp:
                    if hashlib.file_digest(fp, "sha256").hexdigest() != digest:
                        raise ValueError(f"Weight digest differs for {local}")
                upload.append((local, "/" + remote))
    if upload:
        with volume.batch_upload() as batch:
            for local, remote in upload:
                batch.put_file(local, remote)
    return expected


def run():
    torch.set_num_threads(4)
    papers = pd.read_parquet(ROOT / "data/processed_50k/papers.parquet", columns=["openalex_id", "abstract"])
    abstracts = dict(zip(papers.openalex_id, papers.abstract))
    if time.time() > DEADLINE - 1200:
        raise RuntimeError("Too little time remains in the authorized allocation")
    commit_round(4)
    expected = stage_assessment_models()
    with modal.enable_output(), app.run():
        event("app_started", app_id=app.app_id, deadline=DEADLINE)
        stop = threading.Timer(
            max(0, DEADLINE - time.time()),
            subprocess.run,
            args=(["modal", "app", "stop", "--yes", app.app_id],),
            kwargs={"timeout": 30, "check": False},
        )
        stop.daemon = True
        stop.start()
        try:
            inputs = check_inputs.remote(expected)
            if inputs["papers"] != 50000 or inputs["protocol_sha256"] != protocol_digest():
                raise ValueError("Frozen corpus or protocol mismatch")
            w = weights_for(3)
            ctrls = control_jobs()
            evaluate(ctrls, w, abstracts)
            controls = [json.loads((OUT / j["id"] / "assessment.json").read_text()) for j in ctrls]
            fp = sum(x["grade"]["direct"] and not x["expected"] for x in controls)
            tp = sum(x["grade"]["direct"] and x["expected"] for x in controls)
            save_json(
                OUT / "calibration.json",
                {
                    "true_positive": tp,
                    "positive_controls": sum(x["expected"] for x in controls),
                    "false_positive": fp,
                    "negative_controls": sum(not x["expected"] for x in controls),
                    "missed_controls": [
                        j["id"]
                        for j, x in zip(ctrls, controls, strict=True)
                        if x["expected"] and not x["grade"]["direct"]
                    ],
                },
            )
            if fp or tp < 2:
                raise ValueError(
                    "Answerability screen failed to reject all unrelated/unsupported controls or to recognize at least two positive controls"
                )
            history = []
            rankings = {}
            for u in range(3, 51):
                if u > 4 and not train_round(u, abstracts):
                    break
                w = weights_for(u)
                jobs = eval_jobs("val", u, "ppo", False)
                evaluate(jobs, w, abstracts)
                score = stats(jobs)
                history.append(dict(update=u, **score))
                event("validation", update=u, **score)
                if u < 4:
                    continue
                gate = history[-1]["passed"] < 15 and history[-2]["passed"] < 15
                if gate or u == 4:
                    for arm, rerank in (("ranked", False), ("ranked", True), ("ppo", True)):
                        jobs = eval_jobs("val", u, arm, rerank)
                        evaluate(jobs, w, abstracts)
                        comparison = stats(jobs)
                        rankings[(u, arm, rerank)] = comparison
                        event("quality_comparison", update=u, arm=arm, rerank=rerank, **comparison)
                # A weak ordinary trajectory is a reason to test the repair on matched questions.
                # Once both policies remain below the gate, further spend goes to the frozen test comparison.
                if gate and rankings[(u, "ppo", True)]["passed"] < 15:
                    event(
                        "stop_training",
                        reason="below direct-evidence/navigation gate even with title reranking",
                        update=u,
                    )
                    break
                if (
                    len(history) >= 4
                    and max(r["passed"] for r in history[-3:]) < max(r["passed"] for r in history[:-3]) + 3
                ):
                    event(
                        "stop_training",
                        reason="three assessed updates without one more passing question per seed",
                        update=u,
                    )
                    break
                if time.time() > DEADLINE - 1800:
                    break
            candidates = [(r["passed"], r["navigation"], -r["update"], r["update"], False) for r in history]
            candidates.extend(
                (v["passed"], v["navigation"], -u, u, rr) for (u, a, rr), v in rankings.items() if a == "ppo"
            )
            _, _, _, chosen, setting = max(candidates)
            w = weights_for(chosen)
            # Score the two ranked variants on validation even if the early-repair gate never fired.
            for rr in (False, True):
                jobs = eval_jobs("val", chosen, "ranked", rr)
                evaluate(jobs, w, abstracts)
                rankings[(chosen, "ranked", rr)] = stats(jobs)
            summary = {
                "selected_update": chosen,
                "selected_ppo_rerank": setting,
                "training_history": history,
                "validation_comparison": [
                    dict(update=u, arm=a, rerank=rr, **v) for (u, a, rr), v in rankings.items()
                ],
            }
            save_json(OUT / "validation-selection.json", summary)
            test = {}
            for arm, rr in (("ranked", False), ("ranked", True), ("ppo", False), ("ppo", True)):
                jobs = eval_jobs("test", chosen, arm, rr)
                evaluate(jobs, w, abstracts)
                test[f"{arm}-{'titles' if rr else 'ordinary'}"] = stats(jobs)
            save_json(OUT / "heldout-results.json", {"selected_update": chosen, "arms": test})
            event("completed", heldout=test)
        finally:
            stop.cancel()


if __name__ == "__main__":
    with (OUT / ".coordinator.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        run()
