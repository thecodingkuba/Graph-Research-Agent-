"""Run the budget-limited graph adaptation entirely on Modal and retrieve its durable output."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import sys
import sysconfig
import tarfile
import tempfile
import time
import threading

try:
    import modal
except ImportError:
    sys.path.append(
        sysconfig.get_path("purelib", vars={"base": sys.base_prefix, "platbase": sys.base_prefix})
    )
    import modal
if not modal.is_local():
    sys.path[:0] = ["/opt/project", "/opt/project/scripts"]
from modal_ppo_worker import app, base_image, check_inputs, collect, inputs

ROOT = Path(__file__).resolve().parents[1]
ART = Path("agent_outputs/scaled-selector-20261209")
RUN = Path("runs/scaled_search_20261209")
results_volume = modal.Volume.from_name("graph-scaled-selector-results-20261209", create_if_missing=True)
image = base_image
if modal.is_local():
    image = image.add_local_dir(
        ROOT / "src", "/opt/project/src", ignore=["**/__pycache__/**", "**/*.pyc"]
    ).add_local_dir(ROOT / "scripts", "/opt/project/scripts", ignore=["**/__pycache__/**", "**/*.pyc"])


def archive(source, destination, files):
    with tarfile.open(destination, "w:gz", compresslevel=2) as tar:
        for name in files:
            if (source / name).is_file():
                tar.add(source / name, arcname=str(name), recursive=False)


def experiment_files(root):
    for f in (root / ART).rglob("*"):
        if (
            f.is_file()
            and f.suffix in (".json", ".jsonl", ".pt", ".md")
            and not any("cache" in n for n in f.parts)
        ):
            yield f.relative_to(root)
    for f in (root / RUN / "experience").rglob("*.pt"):
        yield f.relative_to(root)
    for f in (root / RUN).glob("optimizer-u*-s*.pt"):
        yield f.relative_to(root)
    yield Path("data_examples/research_overnight_20261209.json")


@app.function(
    image=image,
    volumes={"/persist": results_volume, "/inputs": inputs},
    cpu=(2, 2),
    memory=(6144, 8192),
    timeout=8400,
    max_containers=1,
    retries=0,
)
def coordinate(worker, checker, expected, seed_sha, secondary=False):
    import torch
    import pandas as pd

    root = Path("/persist/work")
    root.mkdir(parents=True, exist_ok=True)
    seed = Path("/persist/seed.tar.gz")
    if secondary and not (root / ART / "graph-test.json").is_file():
        raise ValueError("Complete the primary experiment before the additional stage comparison")
    if not (root / ART / "protocol.json").exists():
        with seed.open("rb") as fp:
            if hashlib.file_digest(fp, "sha256").hexdigest() != seed_sha:
                raise ValueError("Changed seed archive")
        with tarfile.open(seed) as t:
            t.extractall(root, filter="data")
        results_volume.commit()
    os.environ["GRAPH_SELECTOR_ROOT"] = str(root)
    sys.path[:0] = ["/opt/project", "/opt/project/scripts"]
    import run_scaled_agent as driver

    driver.collect = worker
    torch.set_num_threads(2)
    checked = checker.remote(expected)
    if checked["papers"] != 50000 or checked["protocol_sha256"] != driver.protocol_digest():
        raise ValueError("Input fingerprint mismatch")
    budget_remaining = driver.DEADLINE - time.time()
    if budget_remaining < 120:
        raise TimeoutError("Cloud budget exhausted")
    # Every nested worker independently enforces the identical absolute deadline.
    timer = threading.Timer(budget_remaining, lambda: os._exit(124))
    timer.daemon = True
    timer.start()
    prefix = "secondary-" if secondary else ""
    rawlog = driver.log

    def durable_log(event, **fields):
        rawlog(event, **fields)
        if event in ("optimizer", "batch", "complete"):
            (Path("/persist") / f"{prefix}progress.json").write_text(
                json.dumps({"event": event, **fields, "time": time.time()}) + "\n"
            )
            results_volume.commit()

    driver.log = durable_log
    try:
        rows = pd.read_parquet("/inputs/data/papers.parquet", columns=["openalex_id", "abstract"])
        abstracts = dict(zip(rows.openalex_id, rows.abstract, strict=True))
        dest = Path("/persist") / f"{prefix}results.tar.gz"
        if secondary:
            primary = json.loads((root / ART / "graph-selection.json").read_text())["selected"]
            remaining = {"ppo": "graph-u6", "graph-u6": "ppo"}[primary]
            questions = json.loads((root / ART / "agent-queries.json").read_text())
            jobs = driver.make_jobs("secondary-test", remaining, range(3), questions, remaining, 20)
            comparison = driver.evaluate(jobs, driver.weights(remaining), abstracts)
            driver.save_json(root / ART / "graph-secondary-test.json", {remaining: comparison})
            files = [p.relative_to(root) for p in (root / ART / "secondary-test").rglob("*.json")]
            files += [ART / "graph-secondary-test.json", ART / "events.jsonl"]
            driver.log("complete", stage=remaining, results=comparison)
        else:
            driver.finish_experiment(abstracts)
            files = (
                f
                for f in experiment_files(root)
                if f.parts[0] == "agent_outputs" or f.name.startswith("optimizer-u")
            )
        archive(root, dest, files)
        results_volume.commit()
        return {"complete": True, "bytes": dest.stat().st_size}
    finally:
        timer.cancel()
        results_volume.commit()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["launch", "fetch", "status"])
    p.add_argument(
        "--secondary", action="store_true", help="Measure the other fixed PPO stage after primary evaluation"
    )
    a = p.parse_args()
    prefix = "secondary-" if a.secondary else ""
    receipt = ROOT / ART / f"{prefix}detached-receipt.json"
    if a.action == "launch":
        from run_bounded_research import stage_assessment_models

        expected = stage_assessment_models()
        if a.secondary:
            primary = json.loads((ROOT / ART / "detached-receipt.json").read_text())
            result = modal.FunctionCall.from_id(primary["function_call_id"]).get(timeout=0)
            if not result["complete"]:
                raise RuntimeError("Primary experiment still active")
            digest = primary["seed_sha256"]
        else:
            with tempfile.TemporaryDirectory() as d:
                seed = Path(d) / "seed.tar.gz"
                archive(ROOT, seed, experiment_files(ROOT))
                with seed.open("rb") as fp:
                    digest = hashlib.file_digest(fp, "sha256").hexdigest()
                with results_volume.batch_upload(force=True) as up:
                    up.put_file(seed, "/seed.tar.gz")
        with app.run(detach=True):
            call = coordinate.spawn(collect, check_inputs, expected, digest, a.secondary)
            data = {
                "app_id": app.app_id,
                "function_call_id": call.object_id,
                "seed_sha256": digest,
                "launch_utc": datetime.now(timezone.utc).isoformat(),
            }
            receipt.write_text(json.dumps(data, indent=2) + "\n")
            with (ROOT / ART / "events.jsonl").open("a") as f:
                f.write(
                    json.dumps(
                        {"event": "app-started", "time": time.time(), "app_id": app.app_id, "detached": True}
                    )
                    + "\n"
                )
            print(data, flush=True)
        return
    r = json.loads(receipt.read_text())
    call = modal.FunctionCall.from_id(r["function_call_id"])
    if a.action == "status":
        try:
            print(call.get(timeout=0))
        except TimeoutError:
            try:
                print(b"".join(results_volume.read_file(f"/{prefix}progress.json")).decode())
            except FileNotFoundError:
                print("Starting remote controller")
        return
    result = call.get(timeout=10)
    assert result["complete"]
    with tempfile.TemporaryDirectory() as d:
        target = Path(d) / "results.tar.gz"
        with target.open("wb") as fp:
            results_volume.read_file_into_fileobj(f"/{prefix}results.tar.gz", fp)
        if target.stat().st_size != result["bytes"]:
            raise ValueError("Incomplete transfer")
        with tarfile.open(target) as tf:
            # Keep local allocation receipts, merging the cloud's progress events with them.
            for member in tf:
                if member.name in {
                    str(ART / "detached-receipt.json"),
                    str(ART / "secondary-detached-receipt.json"),
                }:
                    continue
                if member.name == str(ART / "events.jsonl"):
                    remote = tf.extractfile(member).read().decode().splitlines()
                    events = ROOT / ART / "events.jsonl"
                    joined = set(events.read_text().splitlines()) | set(remote)
                    events.write_text(
                        "\n".join(sorted(joined, key=lambda line: json.loads(line)["time"])) + "\n"
                    )
                else:
                    tf.extract(member, ROOT, filter="data")
    print(result)


if __name__ == "__main__":
    main()
