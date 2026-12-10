"""Repeat the frozen primary grades in a fresh fleet after the navigation ablations finish."""

import concurrent.futures
import gzip
import hashlib
import io
import json
import queue
import random
import subprocess
import sys
import tarfile
import time
from pathlib import Path

if Path("/opt/project/scripts/run_confirmatory_cloud.py").is_file():
    sys.path[:0] = ["/opt/project", "/opt/project/scripts"]

from run_confirmatory_cloud import OUT, RUN, app, collect, image, inputs, modal, results


def stage():
    manifest = json.loads((OUT / "full-agent-manifest.json").read_text())
    original = json.loads((RUN / "inference-jobs.json").read_text())
    digest = original[0]["protocol_sha256"]
    jobs = []
    src = RUN / "regrade-inputs.tar"
    with tarfile.open(src, "w") as archive:
        for r in manifest:
            for arm in ("ranked", "wide-ppo"):
                source = r["id"] + "-" + arm
                with gzip.open(RUN / "external-traces" / (source + ".json.gz"), "rt") as f:
                    b = json.load(f)
                filtered = {k: b[k] for k in ("trace", "writer_answer", "writer_evidence")}
                data = gzip.compress(json.dumps(filtered).encode(), compresslevel=2, mtime=0)
                member = tarfile.TarInfo(source + ".json.gz")
                member.size = len(data)
                archive.addfile(member, io.BytesIO(data))
                for repeat in (1, 2):
                    jobs.append(
                        dict(
                            id=source + f"-grade{repeat}",
                            source=source,
                            query_id=r["id"],
                            seed=r["seed"],
                            arm=arm,
                            repeat=repeat,
                            kind="confirmatory",
                            panel="regrade",
                            protocol_sha256=digest,
                        )
                    )
    path = RUN / "regrade-jobs.json"
    path.write_text(json.dumps(jobs))
    with inputs.batch_upload(force=True) as up:
        up.put_file(src, "/confirm/regrade-inputs.tar")
        up.put_file(path, "/confirm/regrade-jobs.json")
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (src, path)}


@app.function(
    image=image,
    volumes={"/inputs": inputs, "/persist": results},
    cpu=(2, 2),
    memory=(6144, 8192),
    timeout=9300,
    max_containers=1,
    retries=0,
)
def coordinate_grades(worker, deadline, hashes):
    p = Path("/inputs/confirm")
    out = Path("/persist/regrades")
    out.mkdir(exist_ok=True)
    for filename, sha in hashes.items():
        if hashlib.sha256((p / filename).read_bytes()).hexdigest() != sha:
            raise ValueError("Input hash mismatch")
    jobs = json.loads((p / "regrade-jobs.json").read_text())
    expected = {j["id"] for j in jobs}
    assert len(jobs) == len(expected) == 960
    done = {f.stem for f in out.glob("*.json")}
    messages = queue.Queue()
    events = Path("/persist/regrade-events.jsonl")

    def emit(v):
        with events.open("a") as f:
            f.write(json.dumps(dict(time=time.time(), **v)) + "\n")

    def run(gr):
        if time.time() + 30 >= deadline:
            return
        try:
            for r in worker.remote_gen(
                gr, {s: b"" for s in {j["seed"] for j in gr}}, min(time.time() + 570, deadline)
            ):
                if "job_id" in r or "error" in r or "ready" in r:
                    messages.put(r)
        except Exception as e:
            messages.put(dict(group_error=repr(e), jobs=[j["id"] for j in gr]))

    def progress():
        Path("/persist/regrade-progress.json").write_text(
            json.dumps(dict(completed=len(done), expected=960, time=time.time()))
        )
        results.commit()

    for attempt in range(1, 4):
        pending = [j for j in jobs if j["id"] not in done]
        if not pending or time.time() + 30 >= deadline:
            break
        random.Random(671 + attempt).shuffle(pending)
        emit(dict(attempt=attempt, pending=len(pending)))
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            futures = [pool.submit(run, pending[i : i + 8]) for i in range(0, len(pending), 8)]
            last = 0.0
            while any(not f.done() for f in futures) or not messages.empty():
                try:
                    v = messages.get(timeout=1.0)
                except queue.Empty:
                    v = {}
                if "job_id" in v:
                    uid = v["job_id"]
                    assert uid in expected
                    (out / (uid + ".json")).write_text(json.dumps(v))
                    done.add(uid)
                elif v:
                    emit(v)
                if time.time() - last >= 20:
                    progress()
                    last = time.time()
                if time.time() >= deadline:
                    for f in futures:
                        f.cancel()
                    break
    target = Path("/persist/regrades.tar.gz")
    with tarfile.open(target, "w:gz", compresslevel=2) as t:
        for f in sorted(out.glob("*.json")):
            t.add(f, arcname=f.name)
    progress()
    return dict(completed=len(done), expected=960, bytes=target.stat().st_size)


def main():
    op = sys.argv[1]
    receipt = OUT / "regrade-fleet-receipt.json"
    if op == "launch":
        if receipt.exists():
            raise ValueError("Existing regrade receipt")
        previous = json.loads((OUT / "secondary-fleet-receipt.json").read_text())
        if modal.FunctionCall.from_id(previous["call"]).get(timeout=0)["completed"] != 576:
            raise ValueError("Previous fleet is unfinished")
        apps = json.loads(subprocess.check_output(["modal", "app", "list", "--json"]))
        if any(
            a["App ID"] == previous["app_id"] and (a["State"] != "stopped" or int(a["Tasks"])) for a in apps
        ):
            raise ValueError("Previous fleet active")
        hashes = stage()
        deadline = json.loads((OUT / "fleet-budget.json").read_text())["deadline"]
        with app.run(detach=True):
            c = coordinate_grades.spawn(collect, deadline, hashes)
            receipt.write_text(
                json.dumps(
                    dict(app_id=app.app_id, call=c.object_id, deadline=deadline, inputs=hashes), indent=2
                )
                + "\n"
            )
        return
    if op in ("status", "events"):
        name = "progress.json" if op == "status" else "events.jsonl"
        print(b"".join(results.read_file("/regrade-" + name)).decode()[-3000:])
        return
    call = modal.FunctionCall.from_id(json.loads(receipt.read_text())["call"])
    print(call.get(timeout=10))
    tar = RUN / "regrades.tar.gz"
    with tar.open("wb") as f:
        results.read_file_into_fileobj("/regrades.tar.gz", f)
    with tarfile.open(tar) as t:
        t.extractall(RUN / "regrades", filter="data")
    (OUT / "regrade-events.jsonl").write_bytes(b"".join(results.read_file("/regrade-events.jsonl")))


if __name__ == "__main__":
    main()
