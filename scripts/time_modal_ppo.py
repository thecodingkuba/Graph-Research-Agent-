"""Collect one budget-limited PPO round and import complete on-policy episodes atomically."""

import argparse
import errno
import fcntl
import hashlib
import io
import json
import math
import os
import random
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from train_research_policy import questions

from src.research.policy import Decision, Selector, ppo_update
from src.research.quality import protocol_digest

RUN = ROOT / "agent_outputs/overnight-20261209"
REPORT = RUN / "modal-timing"
MANIFEST = ROOT / "data_examples/research_overnight_20261209.json"
RATE = 0.000553 + 2 * 0.0000131 + 8 * 0.00000222


def seed_dir(seed):
    return ROOT / f"runs/overnight_20261209_grounded-v7_scoped-v2_ppo_s{seed}"


def load(path):
    return torch.load(path, map_location="cpu", weights_only=True)


def weight_bytes(model):
    buf = io.BytesIO()
    torch.save(model, buf)
    return buf.getvalue()


def logrow(path, **row):
    row = dict(time=time.time(), **row)
    with path.open("a") as fp:
        fp.write(json.dumps(row, allow_nan=False) + "\n")
    print(json.dumps(row, allow_nan=False), flush=True)


def jobs_for_round():
    records = questions(MANIFEST)
    train = [r for r in records if r["split"] == "train"]
    val = [r for r in records if r["split"] == "val"]
    snapshots, training, validation, weights = {}, [], [], {}
    for seed in range(3):
        checkpoint = seed_dir(seed) / "trainer.pt"
        saved = load(checkpoint)
        config = json.loads((checkpoint.parent / "config.json").read_text())
        if (
            config["protocol_sha256"] != protocol_digest()
            or config["reward_sha256"]
            != hashlib.sha256((ROOT / "src/research/reward.py").read_bytes()).hexdigest()
            or config["questions_sha256"] != hashlib.sha256(MANIFEST.read_bytes()).hexdigest()
            or config["episodes"] != 32
            or config["reads"] != 20
        ):
            raise ValueError("Local configuration differs from the frozen protocol")
        update = len(saved["history"]) + 1
        snapshots[seed] = saved
        weights[seed] = weight_bytes(saved["last"]["model"])
        rng = random.Random()
        rng.setstate(saved["question_rng"])
        for is_train, items in ((True, [rng.choice(train) for _ in range(32)]), (False, val)):
            for index, item in enumerate(items):
                dest = seed_dir(seed) / f"update-{update}" / f"{'train' if is_train else 'val'}-{index}"
                if dest.exists():
                    continue
                # Unique across run, update and index. Independent of worker ordering.
                stream = f"grounded-v7/scoped-v2/{seed}/{update}/{index}"
                seed64 = int.from_bytes(hashlib.sha256(stream.encode()).digest()[:8], "little") >> 1
                job = {
                    "seed": seed,
                    "update": update,
                    "index": index,
                    "train": is_train,
                    "query": item["query"],
                    "facets": item.get("facets", []),
                    "action_seed": seed64,
                    "protocol_sha256": config["protocol_sha256"],
                }
                (training if is_train else validation).append(job)
    return snapshots, training, validation, weights


def updated_weights(seed, saved):
    directory = seed_dir(seed) / f"update-{len(saved['history']) + 1}"
    path = directory / "selector.pt"
    if path.exists():
        return weight_bytes(load(path)["model"])
    selector = Selector()
    selector.load_state_dict(saved["last"]["model"])
    optimizer = torch.optim.Adam(selector.parameters(), lr=3e-4)
    optimizer.load_state_dict(saved["optimizer"])
    episodes = []
    try:
        for i in range(32):
            batch = load(directory / f"train-{i}/experience.pt")
            episodes.append([Decision(**entry) for entry in batch["decisions"]])
    except FileNotFoundError:
        if path.exists():
            return weight_bytes(load(path)["model"])
        return None
    torch.set_rng_state(batch["torch_rng"])
    ppo_update(selector, optimizer, episodes)
    return weight_bytes(selector.state_dict())


def accept(result, expected, weights, abstracts, app_id, models):
    j = result["job"]
    key = (j["seed"], j["index"])
    if expected.get(key) != j:
        raise ValueError("Returned episode differs from requested job")
    train = j["train"]
    trace = result["trace"]
    if not (
        trace["query"] == j["query"]
        and trace["seed"] == j["seed"]
        and trace["training"] == train
        and trace["retrieval_protocol"] == "grounded-v7"
        and trace["model"] == "research-local"
        and trace["corpus_size"] == 50000
        and trace["read_budget"] == 20
        and len(trace["steps"]) <= 20
        and trace["stop_reason"]
    ):
        raise ValueError("Returned trajectory failed identity checks")
    for span in trace["evidence"]:
        abstract = abstracts[span["paper_id"]]
        if (
            span["abstract_sha256"] != hashlib.sha256(abstract.encode()).hexdigest()
            or abstract[span["start"] : span["end"]] != span["excerpt"]
        ):
            raise ValueError("Source quotation differs from frozen local corpus")
    if train:
        batch = load(io.BytesIO(result["experience"]))
        if batch["query"] != j["query"] or len(batch["decisions"]) != len(trace["steps"]):
            raise ValueError("Decision count or question mismatch")
        model = models[j["seed"]]
        with torch.no_grad():
            for step, decision in zip(trace["steps"], batch["decisions"]):
                d = Decision(**decision)
                dist, value = model(d.features)
                if not (
                    math.isclose(d.log_prob, float(dist.log_prob(torch.tensor(d.action))), abs_tol=1e-5)
                    and math.isclose(d.value, float(value), abs_tol=1e-5)
                    and d.reward in (0, 1, 2)
                    and d.reward == step["reward"]
                    and step["shortlist"][d.action]["id"] == step["picked"]
                ):
                    raise ValueError("On-policy decision, action or reward mismatch")
    else:
        if not 0 <= result["coverage"] <= 1 or not result["brief"]:
            raise ValueError("Invalid validation outcome")
    directory = seed_dir(j["seed"]) / f"update-{j['update']}"
    dest = directory / f"{'train' if train else 'val'}-{j['index']}"
    done = directory / "selector.pt"
    if done.exists() or dest.exists():
        return False
    directory.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory, prefix=".incoming-") as tmp:
        assembled = Path(tmp) / "episode"
        assembled.mkdir()
        (assembled / "trace.json").write_text(json.dumps(trace, indent=2, ensure_ascii=False) + "\n")
        provenance = {
            "app_id": app_id,
            "action_seed": j["action_seed"],
            "backend": "llama.cpp b13093 CUDA, L40S",
            "weight_archive_sha256": hashlib.sha256(weights[j["seed"]]).hexdigest(),
        }
        (assembled / "modal-provenance.json").write_text(json.dumps(provenance, indent=2) + "\n")
        if train:
            (assembled / "experience.pt").write_bytes(result["experience"])
        else:
            (assembled / "coverage.json").write_text(json.dumps(result["coverage"]) + "\n")
            (assembled / "brief.md").write_text(result["brief"])
        if dest.exists() or done.exists():
            return False
        try:
            # macOS renamex_np(RENAME_EXCL) prevents overwriting even an empty local trainer directory.
            import ctypes

            libc = ctypes.CDLL(None, use_errno=True)
            if libc.renamex_np(os.fsencode(assembled), os.fsencode(dest), 4):
                err = ctypes.get_errno()
                if err in (errno.EEXIST, errno.ENOTEMPTY):
                    return False
                raise OSError(err, os.strerror(err))
        except AttributeError:
            raise RuntimeError("This importer requires the macOS coordinator")
    return True


def phase(worker, jobs, weights, abstracts, deadline, log, app_id):
    from queue import Queue

    if not jobs:
        return 0
    expected = {(j["seed"], j["index"]): j for j in jobs}
    models = {}
    for seed, blob in weights.items():
        model = Selector().eval()
        model.load_state_dict(load(io.BytesIO(blob)))
        models[seed] = model
    # Interleave seeds, then shard; no GPU waits on another seed's rollout ordering.
    groups = [[] for _ in range(min(8, len(jobs)))]
    for index, job in enumerate(sorted(jobs, key=lambda j: (j["index"], j["seed"]))):
        groups[index % len(groups)].append(job)
    updates = Queue()

    def consume(group_id, group):
        try:
            for result in worker.remote_gen(
                group, {s: weights[s] for s in {j["seed"] for j in group}}, deadline
            ):
                updates.put((group_id, result))
        except Exception as err:  # noqa: BLE001 -- record remote failures and drain every stream
            updates.put((group_id, {"error": repr(err)}))
        finally:
            updates.put((group_id, None))

    count = 0
    with ThreadPoolExecutor(len(groups)) as pool:
        for i, g in enumerate(groups):
            pool.submit(consume, i, g)
        done = 0
        while done < len(groups):
            g, result = updates.get()
            if result is None:
                done += 1
            elif "ready" in result or "error" in result or "heartbeat" in result:
                logrow(log, phase="train" if jobs[0]["train"] else "val", group=g, **result)
            else:
                adopted = accept(result, expected, weights, abstracts, app_id, models)
                j = result["job"]
                count += adopted
                logrow(
                    log,
                    phase="train" if j["train"] else "val",
                    group=g,
                    seed=j["seed"],
                    index=j["index"],
                    adopted=adopted,
                    steps=len(result["trace"]["steps"]),
                    tokens=result["trace"]["tokens"],
                )
    return count


def main():
    import pandas as pd

    try:
        import modal
    except ImportError:
        import sysconfig

        sys.path.append(
            sysconfig.get_path("purelib", vars={"base": sys.base_prefix, "platbase": sys.base_prefix})
        )
        import modal
    from modal_ppo_worker import app, check_inputs, collect

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--validation-only", type=int, nargs=2, metavar=("SEED", "UPDATE"))
    parser.add_argument(
        "--deadline", type=float, help="Earlier absolute stop time from the original pilot receipt"
    )
    args = parser.parse_args()
    if args.validation_only:
        seed, target = args.validation_only
        if seed not in range(3) or target not in range(1, 51) or args.deadline is None:
            parser.error("Validation continuation requires a seed, update, and the previous deadline")
    torch.set_num_threads(4)
    REPORT.mkdir(parents=True, exist_ok=True)
    lock = (REPORT / ".timing.lock").open("a")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    # Reserve the entire capped allocation up front, including startup and teardown slack.
    ledger = REPORT / "reservations.jsonl"
    reserved = (
        sum(json.loads(line)["usd"] for line in ledger.read_text().splitlines()) if ledger.exists() else 0
    )
    reserve = round(8 * (600 + 180) * RATE + 0.25, 2)
    if reserved + reserve > 45:
        raise RuntimeError("This attempt would exceed the cumulative $45 allocation")
    logrow(
        ledger,
        usd=reserve,
        reason="single timed attempt, max eight L40S workers, 600 seconds plus startup/teardown allowance",
    )
    papers = pd.read_parquet(ROOT / "data/processed_50k/papers.parquet", columns=["openalex_id", "abstract"])
    abstracts = dict(zip(papers.openalex_id, papers.abstract))
    log = REPORT / (datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ") + ".jsonl")
    with modal.enable_output(), app.run():
        check = check_inputs.remote()
        if (
            check["papers"] != 50000
            or check["dimension"] != 768
            or check["protocol_sha256"] != protocol_digest()
        ):
            raise ValueError(f"Cloud preflight differs: {check}")
        snapshots, jobs, validation, weights = jobs_for_round()
        if args.validation_only:
            seed, target = args.validation_only
            if len(snapshots[seed]["history"]) >= target:
                return
            if len(snapshots[seed]["history"]) != target - 1:
                raise ValueError("Unexpected base checkpoint for validation continuation")
            snapshots = {seed: snapshots[seed]}
            jobs = []
            validation = [j for j in validation if j["seed"] == seed]
        began = time.time()
        deadline = min(began + 600, args.deadline) if args.deadline else began + 600
        if deadline <= began + 15:
            return
        logrow(
            log,
            app_id=app.app_id,
            started=began,
            deadline=deadline,
            train_requested=len(jobs),
            updates={s: len(v["history"]) + 1 for s, v in snapshots.items()},
            reservation_usd=reserve,
        )
        # Cancel queued calls as well as allocated workers when capacity is scarce.
        watchdog = threading.Timer(
            max(0, deadline - time.time() + 3),
            subprocess.run,
            args=(["modal", "app", "stop", "--yes", app.app_id],),
            kwargs={"timeout": 30, "check": False},
        )
        watchdog.daemon = True
        watchdog.start()
        try:
            accepted = phase(collect, jobs, weights, abstracts, deadline, log, app.app_id)
            train_ended = time.time()
            post = {}
            if time.time() < deadline - 15:
                for seed, saved in snapshots.items():
                    blob = updated_weights(seed, saved)
                    if blob is not None:
                        post[seed] = blob
            val_jobs = [
                j
                for j in validation
                if j["seed"] in post
                and not (seed_dir(j["seed"]) / f"update-{j['update']}" / f"val-{j['index']}").exists()
            ]
            val_count = (
                phase(collect, val_jobs, post, abstracts, deadline, log, app.app_id)
                if time.time() < deadline - 15
                else 0
            )
            elapsed = time.time() - began
            logrow(
                log,
                finished=True,
                train_adopted=accepted,
                val_adopted=val_count,
                train_wall_seconds=train_ended - began,
                wall_seconds=elapsed,
                allocated_cost_estimate_usd=round(min(780, elapsed + 20) * 8 * RATE, 2),
                next_round_authorized=False,
            )
        finally:
            watchdog.cancel()


if __name__ == "__main__":
    main()
