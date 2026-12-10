"""Run the fixed external agent manifest on a single bounded eight-GPU fleet."""

import concurrent.futures
import gzip
import hashlib
import json
import queue
import random
import sys
import sysconfig
import tarfile
import time
from pathlib import Path

try:
    import modal
except ImportError:
    sys.path.append(
        sysconfig.get_path("purelib", vars={"base": sys.base_prefix, "platbase": sys.base_prefix})
    )
    import modal
if not modal.is_local():
    sys.path[:0] = ["/opt/project", "/opt/project/scripts"]
from modal_ppo_worker import app, base_image, collect, inputs

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "agent_outputs/confirmatory-20261209"
RUN = ROOT / "runs/confirmatory-20261209"
results = modal.Volume.from_name("graph-confirmatory-20261209-results", create_if_missing=True)
image = base_image
if modal.is_local():
    image = image.add_local_dir(
        ROOT / "src", "/opt/project/src", ignore=["**/__pycache__/**", "**/*.pyc"]
    ).add_local_dir(ROOT / "scripts", "/opt/project/scripts", ignore=["**/__pycache__/**", "**/*.pyc"])


def stage(secondary=False):
    sys.path.insert(0, str(ROOT))
    from src.research.quality import protocol_digest

    jobs = []
    panel = json.loads((OUT / "secondary-protocol.json").read_text()) if secondary else {}
    for row in json.loads((OUT / "full-agent-manifest.json").read_text()):
        if secondary and row["id"] not in panel["sample"]:
            continue
        for arm in panel["arms"] if secondary else ("ranked", "wide-ppo"):
            jobs.append(
                dict(
                    kind="confirmatory",
                    id=f"{row['id']}-{arm}",
                    query_id=row["id"],
                    query=row["query"],
                    seed=row["seed"],
                    arm=arm,
                    protocol_sha256=protocol_digest(),
                )
            )
    if secondary:
        for j in jobs:
            j.update(
                panel="secondary",
                weights_key=("supervised" if j["arm"] == "wide-supervised" else "ppo") + f"-s{j['seed']}",
            )
        jobs.sort(key=lambda j: panel["sample"].index(j["query_id"]))
    prefix = "secondary-" if secondary else ""
    path = RUN / (prefix + "inference-jobs.json")
    path.write_text(json.dumps(jobs))
    bm = Path((RUN / "bm25-path.txt").read_text())
    files = {
        f"/confirm/litsearch/{name}": RUN / "litsearch" / name
        for name in ("papers.parquet", "graph.pt", "sage-vectors.pt")
    }
    files.update({f"/confirm/weights/ppo-s{s}.pt": OUT / f"checkpoints/ppo-s{s}.pt" for s in range(3)})
    files.update({f"/confirm/bm25/{bm.name}": bm, f"/confirm/{prefix}inference-jobs.json": path})
    if secondary:
        files.update(
            {
                f"/confirm/litsearch/{label}-vectors.pt": RUN / f"litsearch/{label}-vectors.pt"
                for label in ("mlp", "gat", "walk")
            }
        )
        files.update(
            {
                f"/confirm/weights/supervised-s{s}.pt": OUT / f"checkpoints/supervised-s{s}.pt"
                for s in range(3)
            }
        )
    hashes = {}
    for dest, src in files.items():
        with src.open("rb") as fp:
            hashes[dest] = hashlib.file_digest(fp, "sha256").hexdigest()
    (OUT / (prefix + "inference-inputs.json")).write_text(json.dumps(hashes, indent=2) + "\n")
    with inputs.batch_upload(force=True) as upload:
        for dest, src in files.items():
            upload.put_file(src, dest)
    return hashes


@app.function(
    image=image,
    volumes={"/inputs": inputs, "/persist": results},
    cpu=(2, 2),
    memory=(6144, 8192),
    timeout=9300,
    max_containers=1,
    retries=0,
)
def coordinate(worker, deadline, hashes, secondary=False):
    from pathlib import Path

    for dest, expected in hashes.items():
        with (Path("/inputs") / dest.lstrip("/")).open("rb") as fp:
            if hashlib.file_digest(fp, "sha256").hexdigest() != expected:
                raise ValueError("Input digest mismatch " + dest)
    prefix = "secondary-" if secondary else ""
    folder = Path("/persist") / (prefix + "traces")
    folder.mkdir(exist_ok=True)
    path = Path("/persist") / (prefix + "progress.json")
    events = Path("/persist") / (prefix + "events.jsonl")
    jobs = json.loads((Path("/inputs/confirm") / (prefix + "inference-jobs.json")).read_text())
    weights = {s: Path(f"/inputs/confirm/weights/ppo-s{s}.pt").read_bytes() for s in range(3)}
    if secondary:
        weights = {
            f"{phase}-s{s}": Path(f"/inputs/confirm/weights/{phase}-s{s}.pt").read_bytes()
            for phase in ("ppo", "supervised")
            for s in range(3)
        }
    expected = {j["id"] for j in jobs}
    assert len(expected) == (576 if secondary else 480)

    def emit(event):
        with events.open("a") as f:
            f.write(json.dumps(dict(time=time.time(), **event)) + "\n")

    q = queue.Queue()

    def run(group):
        if time.time() + 30 >= deadline:
            return
        try:
            end = min(deadline, time.time() + 570)
            for v in worker.remote_gen(
                group, {s: weights[s] for s in {j.get("weights_key", j["seed"]) for j in group}}, end
            ):
                if "job_id" in v or "error" in v or "ready" in v:
                    q.put(v)
        except Exception as e:
            q.put(dict(group_error=repr(e), jobs=[j["id"] for j in group]))

    done = {p.name.removesuffix(".json.gz") for p in folder.glob("*.json.gz")}

    def progress():
        path.write_text(
            json.dumps(
                dict(completed=len(done), expected=len(expected), time=time.time(), deadline=deadline)
            )
        )
        results.commit()

    progress()
    for attempt in range(1, 4):
        pending = [j for j in jobs if j["id"] not in done]
        if not pending or time.time() + 30 >= deadline:
            break
        shuffle = random.Random(224 + attempt)
        if secondary:
            # Preserve contiguous eight-question waves, shuffle their six arms within a wave.
            for i in range(0, len(pending), 48):
                part = pending[i : i + 48]
                shuffle.shuffle(part)
                pending[i : i + 48] = part
        else:
            shuffle.shuffle(pending)
        emit({"attempt": attempt, "pending": len(pending)})
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            futures = [pool.submit(run, pending[i : i + 8]) for i in range(0, len(pending), 8)]
            last = time.time()
            while any(not f.done() for f in futures) or not q.empty():
                try:
                    v = q.get(timeout=2)
                except queue.Empty:
                    v = {}
                if "job_id" in v:
                    uid = v["job_id"]
                    assert uid in expected
                    with gzip.open(folder / (uid + ".tmp"), "wt", compresslevel=2) as fp:
                        json.dump(v, fp)
                    (folder / (uid + ".tmp")).replace(folder / (uid + ".json.gz"))
                    done.add(uid)
                elif v:
                    emit(v)
                if time.time() - last > 20:
                    progress()
                    last = time.time()
                if time.time() >= deadline:
                    for f in futures:
                        f.cancel()
                    break
    progress()
    output = Path("/persist") / (prefix + "results.tar")
    with tarfile.open(output, "w") as t:
        for p in sorted(folder.glob("*.json.gz")):
            t.add(p, arcname=p.name)
    results.commit()
    return {
        "completed": len(done),
        "expected": len(expected),
        "bytes": output.stat().st_size,
        "last_utc": time.time(),
    }


def main():
    action = sys.argv[1]
    secondary = "--secondary" in sys.argv
    prefix = "secondary-" if secondary else ""
    receipt = OUT / (prefix + "fleet-receipt.json")
    if action == "launch":
        if receipt.exists():
            raise ValueError("Existing fleet receipt; reuse it")
        if secondary:
            primary = json.loads((OUT / "fleet-receipt.json").read_text())
            if modal.FunctionCall.from_id(primary["call"]).get(timeout=0)["completed"] != 480:
                raise RuntimeError("Primary incomplete")
            import subprocess

            apps = json.loads(subprocess.check_output(["modal", "app", "list", "--json"]))
            if any(
                a["App ID"] == primary["app_id"] and (int(a["Tasks"]) or a["State"] != "stopped")
                for a in apps
            ):
                raise RuntimeError("Primary fleet still active")
        hashes = stage(secondary)
        # Keep the original absolute cutoff through technical restarts.
        budget_file = OUT / "fleet-budget.json"
        if not budget_file.exists():
            start = time.time()
            budget_file.write_text(
                json.dumps(dict(start=start, deadline=start + 155 * 60), indent=2) + "\n"
            )
        deadline = json.loads(budget_file.read_text())["deadline"]
        with app.run(detach=True):
            call = coordinate.spawn(collect, deadline, hashes, secondary)
            receipt.write_text(
                json.dumps(dict(app_id=app.app_id, call=call.object_id, deadline=deadline), indent=2) + "\n"
            )
            print(receipt.read_text(), flush=True)
        return
    if action == "events":
        print(b"".join(results.read_file("/" + prefix + "events.jsonl")).decode()[-3500:])
        return
    if action == "status":
        print(b"".join(results.read_file("/" + prefix + "progress.json")).decode())
        return
    who = json.loads(receipt.read_text())
    print(modal.FunctionCall.from_id(who["call"]).get(timeout=10))
    target = RUN / (prefix + "external-traces")
    target.mkdir(exist_ok=True)
    with (RUN / (prefix + "traces.tar")).open("wb") as fp:
        results.read_file_into_fileobj("/" + prefix + "results.tar", fp)
    with tarfile.open(RUN / (prefix + "traces.tar")) as t:
        t.extractall(target, filter="data")
    (OUT / (prefix + "fleet-events.jsonl")).write_bytes(
        b"".join(results.read_file("/" + prefix + "events.jsonl"))
    )


if __name__ == "__main__":
    main()
