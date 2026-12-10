"""Coordinate six true on-policy updates and the source-disjoint paired evaluation on Modal."""

import concurrent.futures
import gzip
import hashlib
import io
import json
from pathlib import Path
import queue
import random
import subprocess
import sys
import tarfile
import time

if Path("/opt/project/scripts/run_confirmatory_cloud.py").is_file():
    sys.path[:0] = ["/opt/project", "/opt/project/scripts"]
from run_confirmatory_cloud import OUT, RUN, app, collect, image, inputs, modal, results


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(p):
    return json.loads(p.read_text())


def save(p, x):
    p.write_text(json.dumps(x, indent=2) + "\n")


def stage():
    m = read(OUT / "online-manifest.json")
    native = {r["id"]: r for r in read(OUT / "native-source-queries.json")}
    external = {r["id"]: r for r in read(OUT / "external-queries.json")}
    fingerprint = read(RUN / "inference-jobs.json")[0]["protocol_sha256"]

    def obj(q, s, panel, arm, suffix):
        return dict(
            id=f"{panel}-{q['id']}-{suffix}",
            query_id=q["id"],
            query=q["query"],
            seed=s,
            arm=arm,
            panel=panel,
            kind="confirmatory" if panel == "online-test" else "online-native",
            protocol_sha256=fingerprint,
        )

    jobs = []
    for i, r in enumerate(m["train"]):
        j = obj(native[r["id"]], r["seed"], "online-train", "wide-ppo", f"s{r['seed']}")
        j.update(update=r["update"], action_seed=900001 + i, weights_key=f"s{r['seed']}")
        jobs.append(j)
    for panel, items, lookup in [
        ("online-dev", [dict(id=k, seed=s) for k in m["development"] for s in range(3)], native),
        ("online-test", m["test"], external),
    ]:
        for r in items:
            for arm in ("wide-initial", "wide-online"):
                j = obj(lookup[r["id"]], r["seed"], panel, arm, arm + f"-s{r['seed']}")
                j.update(weights_key=arm + f"-s{r['seed']}")
                jobs.append(j)
    assert len(jobs) == 2008 and len({j["id"] for j in jobs}) == 2008
    # Worker jobs have no annotation fields. Native clicks exist only on the controller's own volume.
    packet = dict(
        jobs=jobs,
        native_training_gold={r["id"]: native[r["id"]]["gold"] for r in m["train"]},
        initial={str(s): digest((OUT / f"checkpoints/ppo-s{s}.pt").read_bytes()) for s in range(3)},
    )
    path = RUN / "online-configuration.json"
    save(path, packet)
    with results.batch_upload(force=True) as up:
        up.put_file(path, "/online-configuration.json")
    return digest(path.read_bytes())


@app.function(
    image=image,
    volumes={"/inputs": inputs, "/persist": results},
    cpu=(2, 2),
    memory=(6144, 8192),
    timeout=9300,
    max_containers=1,
    retries=0,
)
def coordinator(worker, deadline, config_sha):
    import torch
    import pandas as pd
    from src.research.policy import Decision, ppo_update
    from src.research.search_selector import from_bundle

    torch.set_num_threads(2)
    packet = Path("/persist/online-configuration.json")
    assert digest(packet.read_bytes()) == config_sha
    cfg = read(packet)
    jobs = cfg["jobs"]
    out = Path("/persist/online")
    out.mkdir(exist_ok=True)
    logs = out / "episodes"
    ex = out / "experience"
    ck = out / "checkpoints"
    for p in (logs, ex, ck):
        p.mkdir(exist_ok=True)
    events = out / "events.jsonl"
    prog = out / "progress.json"
    papers = pd.read_parquet(
        "/inputs/data/papers.parquet", columns=["openalex_id", "title", "abstract"]
    ).set_index("openalex_id")
    abstracts = papers["abstract"].fillna("").astype(str).to_dict()
    titles = papers["title"].fillna("").astype(str).to_dict()
    initials = {s: Path(f"/inputs/confirm/weights/ppo-s{s}.pt").read_bytes() for s in range(3)}
    assert all(digest(v) == cfg["initial"][str(k)] for k, v in initials.items())

    def log(**event):
        with events.open("a") as f:
            f.write(json.dumps(dict(time=time.time(), **event)) + "\n")

    def progress(stage):
        save(
            prog,
            dict(
                stage=stage,
                saved=len(list(logs.glob("*.json.gz"))),
                total=len(jobs),
                time=time.time(),
                deadline=deadline,
            ),
        )
        results.commit()

    def train_record(r):
        js = r["steps"]
        if len(js) > 8 or len({s["picked"] for s in js}) != len(js):
            raise ValueError("Invalid read budget or repeated choice")
        for ix, s in enumerate(js):
            if s["picked"] != s["shortlist"][s["rank"] - 1] or titles[s["picked"]] != s["title"]:
                raise ValueError("Invalid returned action")
        for e in r["evidence"]:
            raw = abstracts[e["paper_id"]]
            if not 0 <= e["start"] < e["end"] <= len(raw) or digest(raw.encode()) != e["abstract_sha256"]:
                raise ValueError("Invalid evidence offsets")

    def run_batch(stage, batch, weights):
        if time.time() + 25 >= deadline:
            raise TimeoutError("Global compute cutoff")
        weights_sha = {k: digest(v) for k, v in weights.items()}
        for j in batch:
            j["weight_sha"] = weights_sha[j["weights_key"]]
        expected = {j["id"]: j for j in batch}
        done = set()
        for j in batch:
            f = logs / (j["id"] + ".json.gz")
            if f.is_file():
                with gzip.open(f, "rt") as fp:
                    data = json.load(fp)
                if data["weight_sha"] != j["weight_sha"] or (
                    j["panel"] == "online-train" and not (ex / (j["id"] + ".pt")).is_file()
                ):
                    raise ValueError("Invalid stage recovery")
                done.add(j["id"])
        messages = queue.Queue()

        def call(gr):
            if time.time() + 25 >= deadline:
                return
            try:
                selected = {j["weights_key"]: weights[j["weights_key"]] for j in gr}
                for v in worker.remote_gen(gr, selected, min(time.time() + 575, deadline)):
                    if "job_id" in v or "error" in v or "ready" in v:
                        messages.put(v)
            except Exception as err:
                messages.put(dict(group_error=repr(err), jobs=[j["id"] for j in gr]))

        for attempt in range(1, 4):
            pending = [j for j in batch if j["id"] not in done]
            if not pending:
                break
            if time.time() + 25 >= deadline:
                break
            random.Random(149 + attempt).shuffle(pending)
            log(stage=stage, attempt=attempt, pending=len(pending))
            progress(stage)
            with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
                fs = [pool.submit(call, pending[i : i + 8]) for i in range(0, len(pending), 8)]
                last = time.time()
                while any(not f.done() for f in fs) or not messages.empty():
                    try:
                        v = messages.get(timeout=1)
                    except queue.Empty:
                        v = {}
                    if "job_id" in v:
                        uid = v["job_id"]
                        j = expected[uid]
                        assert v["seed"] == j["seed"] and v["query_id"] == j["query_id"]
                        v["weight_sha"] = j["weight_sha"]
                        if j["kind"] == "online-native":
                            train_record(v)
                        if j["panel"] == "online-train":
                            payload = v.pop("experience")
                            tmp = ex / (uid + ".tmp")
                            tmp.write_bytes(payload)
                            tmp.replace(ex / (uid + ".pt"))
                        dest = logs / (uid + ".json.gz")
                        with gzip.open(logs / (uid + ".tmp"), "wt", compresslevel=2) as fp:
                            json.dump(v, fp)
                        (logs / (uid + ".tmp")).replace(dest)
                        done.add(uid)
                    elif v:
                        log(stage=stage, **v)
                    if time.time() - last > 25:
                        progress(stage)
                        last = time.time()
                    if time.time() >= deadline:
                        for f in fs:
                            f.cancel()
                        break
        progress(stage)
        if len(done) != len(batch):
            raise RuntimeError(f"Incomplete {stage}: {len(done)}/{len(batch)}")

    def prior(seed, u):
        return initials[seed] if u == 1 else (ck / f"update-{u - 1}-s{seed}.pt").read_bytes()

    history = read(out / "training.json") if (out / "training.json").exists() else {}
    for u in range(1, 7):
        batch = [j for j in jobs if j.get("update") == u]
        weights = {f"s{s}": prior(s, u) for s in range(3)}
        run_batch(f"update-{u}", batch, weights)
        for s in range(3):
            key = f"update-{u}-s{s}"
            target = ck / (key + ".pt")
            if key in history and target.is_file() and (ck / (key + "-optimizer.pt")).is_file():
                continue
            bundle = torch.load(io.BytesIO(weights[f"s{s}"]), weights_only=True)
            actor = from_bundle(bundle)
            shared = [v for k, v in actor.named_parameters() if not k.startswith("context_")]
            opt = torch.optim.Adam(
                [
                    dict(params=shared, lr=0.0001),
                    dict(params=[actor.context_actor, actor.context_critic], lr=0.01),
                ]
            )
            if u > 1:
                opt.load_state_dict(torch.load(ck / f"update-{u - 1}-s{s}-optimizer.pt", weights_only=True))
            episodes = []
            hits = 0
            offered = 0
            maxlog = 0.0
            scoped_reward = 0.0
            for j in (j for j in batch if j["seed"] == s):
                uid = j["id"]
                with gzip.open(logs / (uid + ".json.gz"), "rt") as f:
                    r = json.load(f)
                data = torch.load(ex / (uid + ".pt"), weights_only=True)
                assert len(data) == len(r["steps"])
                gold = set(cfg["native_training_gold"][j["query_id"]])
                seen = False
                offered += int(any(gold.intersection(v["shortlist"]) for v in r["steps"]))
                ep = []
                for d, step in zip(data, r["steps"], strict=True):
                    assert (
                        d["action"] == step["rank"] - 1
                        and 0 <= d["reward"] <= 2
                        and d["reward"] == step["gain"]
                    )
                    with torch.inference_mode():
                        dist, _ = actor(d["features"])
                        lp = dist.log_prob(torch.tensor(d["action"])).item()
                    maxlog = max(maxlog, abs(lp - d["log_prob"]))
                    bonus = bool(step["picked"] in gold and not seen)
                    seen |= bonus
                    scoped_reward += d["reward"]
                    d["reward"] = 0.25 * d["reward"] + int(bonus)
                    ep.append(Decision(**d))
                hits += int(seen)
                episodes.append(ep)
            if maxlog > 0.004:
                raise ValueError("Behavior log probability mismatch " + str(maxlog))
            torch.manual_seed(1729 + s * 1009 + u)
            stats = ppo_update(actor, opt, episodes, passes=3, batch_size=64)
            torch.save(
                dict(bundle, model=actor.state_dict(), phase="online-ppo", online_update=u, seed=s), target
            )
            torch.save(opt.state_dict(), ck / (key + "-optimizer.pt"))
            history[key] = dict(
                stats,
                max_behavior_log_error=maxlog,
                clicked_read=hits,
                clicked_offered=offered,
                unweighted_gain=scoped_reward,
                episodes=len(episodes),
                weight_sha=digest(target.read_bytes()),
                context_actor=actor.context_actor.detach().tolist(),
            )
            save(out / "training.json", history)
            results.commit()
    weights = {f"wide-initial-s{s}": initials[s] for s in range(3)}
    weights.update({f"wide-online-s{s}": (ck / f"update-6-s{s}.pt").read_bytes() for s in range(3)})
    for panel in ("online-dev", "online-test"):
        run_batch(panel, [j for j in jobs if j["panel"] == panel], weights)
    final = Path("/persist/online-study.tar.gz")
    with tarfile.open(final, "w:gz", compresslevel=2) as t:
        for p in out.rglob("*"):
            if p.is_file() and "experience" not in p.parts:
                t.add(p, arcname=p.relative_to(out))
    experience_tar = Path("/persist/online-experience.tar")
    with tarfile.open(experience_tar, "w") as archive:
        for item in sorted(ex.glob("*.pt")):
            archive.add(item, arcname=item.name)
    with experience_tar.open("rb") as fp:
        experience_sha = hashlib.file_digest(fp, "sha256").hexdigest()
    progress("complete")
    return dict(
        experience_bytes=experience_tar.stat().st_size,
        experience_sha256=experience_sha,
        complete=True,
        episodes=len(list(logs.glob("*.json.gz"))),
        bytes=final.stat().st_size,
        training_experience=len(list(ex.glob("*.pt"))),
    )


def main():
    op = sys.argv[1]
    receipt = OUT / "online-fleet-receipt.json"
    if op == "launch":
        if receipt.exists():
            raise ValueError("Existing online fleet receipt")
        previous = read(OUT / "regrade-fleet-receipt.json")
        if modal.FunctionCall.from_id(previous["call"]).get(timeout=0)["completed"] != 960:
            raise ValueError("Previous fleet unfinished")
        apps = json.loads(subprocess.check_output(["modal", "app", "list", "--json"]))
        if any(
            a["App ID"] == previous["app_id"] and (a["State"] != "stopped" or int(a["Tasks"])) for a in apps
        ):
            raise ValueError("Previous fleet active")
        sha = stage()
        deadline = read(OUT / "fleet-budget.json")["deadline"]
        with app.run(detach=True):
            c = coordinator.spawn(collect, deadline, sha)
            save(receipt, dict(app_id=app.app_id, call=c.object_id, deadline=deadline, inputs_sha256=sha))
        return
    if op in ("status", "events"):
        name = "progress.json" if op == "status" else "events.jsonl"
        print(b"".join(results.read_file("/online/" + name)).decode()[-2200:])
        return
    call = modal.FunctionCall.from_id(read(receipt)["call"])
    data = call.get(timeout=10)
    print(data)
    assert data["complete"] and data["episodes"] == 2008
    tar = RUN / "online-study.tar.gz"
    with tar.open("wb") as f:
        results.read_file_into_fileobj("/online-study.tar.gz", f)
    assert tar.stat().st_size == data["bytes"]
    with tarfile.open(tar) as t:
        t.extractall(RUN / "online", filter="data")
    dest = RUN / "online-experience.tar"
    with dest.with_suffix(".part").open("wb") as fp:
        results.read_file_into_fileobj("/online-experience.tar", fp)
    with dest.with_suffix(".part").open("rb") as fp:
        assert hashlib.file_digest(fp, "sha256").hexdigest() == data["experience_sha256"]
    dest.with_suffix(".part").replace(dest)
    save(OUT / "online-completion.json", data)


if __name__ == "__main__":
    main()
