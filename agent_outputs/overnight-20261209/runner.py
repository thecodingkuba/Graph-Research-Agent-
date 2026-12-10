"""Local supervisor for the December 9 research-agent experiment."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from hashlib import sha256
import json
import os
import subprocess
import sys
import threading
import time

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))
from src.research.language import local_endpoint
from src.research.retrieval import CONTROLLERS, RANKERS

PY = str(ROOT / ".venv/bin/python")
MANIFEST = "data_examples/research_overnight_20261209.json"
WALK = Path("runs/research_deepwalk_50k_20261209.pt")
GAT = Path("runs/overnight_20261209_gat50k")
revision_file = OUT / "active-retrieval.json"
REVISION = json.loads(revision_file.read_text())["protocol"] if revision_file.exists() else "dense-v1"
if REVISION not in ("dense-v1","screened-v3","focused-v4","concept-v5", "topic-v6", "grounded-v7"):
    raise ValueError("Unexpected experiment revision")
REWARD = json.loads(revision_file.read_text()).get("reward","gain-v1") if revision_file.exists() else "gain-v1"
if REWARD not in ("gain-v1","scoped-v2"):
    raise ValueError("Unexpected reward protocol")
EXPERIMENT = REVISION if REWARD == "gain-v1" else REVISION+"_"+REWARD
WORK = OUT if EXPERIMENT == "dense-v1" else OUT/"revisions"/EXPERIMENT
WORK.mkdir(parents=True,exist_ok=True)
MATRIX = WORK / "all-methods"
EVENTS = OUT / "events.jsonl"
MUTEX = threading.Lock()
ACTIVE = {}
FAILED = {}
ENV = dict(os.environ, HF_HUB_OFFLINE="1", PYTHONUNBUFFERED="1", TOKENIZERS_PARALLELISM="false",
           OMP_NUM_THREADS="2", OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="2")
ENV.pop("RESEARCH_LLM_KEY", None)
ENV["RESEARCH_RETRIEVAL"] = REVISION
ENV["RESEARCH_REWARD_PROTOCOL"] = REWARD
EXPECTED = "142e61f2b19d84478dc39725b2ad7eab394ce88bfd5e28a51488d4d35ab23e10"


def stamp():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def event(stage, state, **extra):
    with MUTEX, EVENTS.open("a") as fp:
        fp.write(json.dumps(dict(time=stamp(), protocol=REVISION, reward=REWARD, stage=stage, state=state, **extra)) + "\n")


def seed_dir(seed):
    suffix = "" if REVISION=="dense-v1" else EXPERIMENT+"_"
    return Path(f"runs/overnight_20261209_{suffix}ppo_s{seed}")


def read_json(path, default):
    return json.loads(path.read_text()) if path.is_file() else default


def completed_update(seed):
    return len(read_json(seed_dir(seed) / "history.json", []))


def task(name, script, args, done, attempts=3):
    if done():
        return True
    log = OUT / "logs" / (name + ".log")
    for attempt in range(1, attempts + 1):
        # Historical runs keep their original code and immutable resume checks as the main worktree evolves.
        receipt = OUT / "frozen-source.json"
        code_root = Path(read_json(receipt, {}).get("code_root", ROOT))
        call_args = list(args)
        if code_root != ROOT and script in {"evaluate_research.py", "train_research_policy.py"}:
            call_args += ["--data-dir", ROOT / "data/processed_50k"]
            if script == "evaluate_research.py":
                call_args += ["--mlp-run", ROOT / "runs/mlp_deg_s0"]
                if "--gat-run" not in call_args:
                    call_args += ["--gat-run", ROOT / "runs/s8k_gat_deg"]
        argv = [PY, "-u", str(code_root / "scripts" / script), *map(str, call_args)]
        with log.open("a") as fp:
            fp.write(f"\n{stamp()} {json.dumps(argv)}\n")
            fp.flush()
            proc = subprocess.Popen(argv, stdout=fp, stderr=subprocess.STDOUT, env=ENV)
            with MUTEX:
                ACTIVE[name] = proc.pid
            event(name, "started", pid=proc.pid, attempt=attempt)
            code = proc.wait()
        with MUTEX:
            ACTIVE.pop(name, None)
        if code == 0 and done():
            event(name, "complete")
            return True
        event(name, "retry" if attempt < attempts else "failed", exit_code=code, log=log.name)
        if attempt < attempts:
            time.sleep(10 * attempt)
    with MUTEX:
        FAILED[name] = log.name
    return False


def build_walk():
    # An already running first build can finish while the supervisor is being installed.
    while not WALK.exists():
        ps = subprocess.run(["ps", "-p", "32832", "-o", "command="], capture_output=True, text=True)
        if ps.returncode or "build_walk_index.py" not in ps.stdout or WALK.name not in ps.stdout:
            break
        time.sleep(5)
    return task("deepwalk", "build_walk_index.py", ["--data-dir", "data/processed_50k", "--out", WALK],
                   WALK.is_file)


def fit_gat():
    return task("gat-50k", "train.py", ["--data-dir", "data/processed_50k", "--encoder", "gat", "--degree",
                 "--name", GAT.name, "--seed", 0, "--device", "cpu", "--no-baselines", "--resume-fit",
                 "--encoder-only"], lambda: (GAT/"fit-complete.json").is_file())


def train(seed, update, first=False):
    directory = seed_dir(seed)
    args = [MANIFEST, "--out", directory, "--resume", "--seed", seed, "--through-update", update,
            "--updates", 50, "--episodes", 32, "--reads", 20]
    if first:
        args += ["--collect-first", 1]
    done = lambda: completed_update(seed) >= update
    if first:
        done = lambda: completed_update(seed) >= 1 or (directory/"update-1/train-0/experience.pt").is_file()
    return task(f"ppo-s{seed}-" + ("first" if first else f"u{update:02}"), "train_research_policy.py", args, done)


def evaluate(name, args, limit=20):
    dest = WORK / name
    target = dest / ("usage.json" if limit == 20 else f"completed-question-{limit-1}.json")
    return task(f"{name}-q{limit:02}", "evaluate_research.py", [MANIFEST, "--out", dest, "--resume",
                "--through-question", limit, "--budgets", 5, 10, 15, 20, *args], target.is_file)


def status():
    lines = ["# Overnight research runs", "", f"Updated {stamp()}.", "",
             "| PPO seed | Finished updates | Current training episodes saved | Latest validation coverage |",
             "|---|---:|---:|---:|"]
    for seed in range(3):
        d = seed_dir(seed)
        history = read_json(d/"history.json", [])
        n = len(history)
        eps = len(list((d/f"update-{n+1}").glob("train-*/experience.pt")))
        last = history[-1]["validation_coverage"] if n else "pending"
        lines.append(f"| {seed} | {n}/50 | {eps}/32 | {last} |")
    with MUTEX:
        jobs, failures = dict(ACTIVE), dict(FAILED)
    lines += ["",f"Active retrieval protocol: {REVISION}. Reward protocol: {REWARD}.", "", "Active jobs: " + (", ".join(f"{k} (PID {v})" for k,v in jobs.items()) or "between stages"),
              "", "DeepWalk: " + ("complete" if WALK.exists() else "building or queued"),
              "", "50k GAT: " + ("complete" if (GAT/"fit-complete.json").exists() else
                  (f"{len(read_json(GAT/'fit-history.json', []))} epochs saved" if (GAT/"config.json").exists() else "queued")),
              "", "Evaluation jobs:", ""]
    for name in ["ranked-baseline", "all-methods"]+[f"paired-s{i}" for i in range(3)]:
        d = WORK / name
        f = len(list(d.glob("completed-question-*.json")))
        lines.append(f"- {name}: " + ("complete" if (d/"usage.json").is_file() else f"{f}/20 questions saved"))
    if REVISION != "dense-v1":
        counts = {"original":0,"recovered":0,"needs diagnosis":0}
        for seed in range(3):
            for qf in seed_dir(seed).glob("update-*/trajectory-quality/completed.json"):
                for item in read_json(qf,{})["reviewed"]:
                    outcome = "needs diagnosis" if not item["selected"] else ("original" if item["selected"]=="original" else "recovered")
                    counts[outcome]+=1
        lines += ["", "Validation trajectory reviews: " + ", ".join(f"{k} {v}" for k,v in counts.items()),
                  "", "[Development comparison](trajectory-review/REPORT.md)"]
    if failures:
        lines += ["", "Failures:", "", *[f"- {k}: logs/{v}" for k,v in failures.items()]]
    lines += ["", "The final quality measure needs independent human grades. Validation coverage is an automated proxy.",
              "", "[Event log](events.jsonl) · [Frozen questions](../../data_examples/research_overnight_20261209.json)"]
    report = "\n".join(lines) + "\n"
    tmp = OUT/"STATUS.tmp"
    tmp.write_text(report)
    tmp.replace(OUT/"STATUS.md")
    if datetime.now().hour >= 8 and not (OUT/"morning-report.md").exists():
        (OUT/"morning-report.md").write_text(report)


def main():
    if (WORK/"finished.json").is_file():
        return
    if (WORK/"needs-recovery.json").exists():
        time.sleep(180)
    if sha256(Path(MANIFEST).read_bytes()).hexdigest() != EXPECTED:
        raise RuntimeError("Frozen question manifest changed")
    (OUT/"logs").mkdir(exist_ok=True)
    os.environ.pop("RESEARCH_LLM_URL", None)
    os.environ["RESEARCH_LOCAL_PORT"] = "18946"
    with local_endpoint() as url, ThreadPoolExecutor(2) as pool:
        ENV["RESEARCH_LLM_URL"] = url
        walk = pool.submit(build_walk)
        gat = pool.submit(fit_gat)
        stop = threading.Event()
        def report_loop():
            while not stop.is_set():
                status()
                stop.wait(30)
        ticker = threading.Thread(target=report_loop, daemon=True)
        ticker.start()
        try:
            eligible = [s for s in range(3) if train(s, 1, first=True)]
            evaluate("ranked-baseline", ["--arms","gnn"], 1)
            matrix_args = ["--arms",*CONTROLLERS,*RANKERS,"--next-read",*RANKERS,
                           "--walk-index",WALK,"--gat-run",GAT]
            for u in range(1,51):
                for seed in eligible.copy():
                    if not train(seed,u):
                        eligible.remove(seed)
                    elif REVISION != "dense-v1":
                        receipt = seed_dir(seed)/f"update-{u}"/"trajectory-quality"/"completed.json"
                        task(f"trajectory-review-s{seed}-u{u:02}", "review_checkpoint_trajectories.py",
                             [seed_dir(seed),u],receipt.is_file)
                if u <= 20:
                    evaluate("ranked-baseline", ["--arms","gnn"], u)
                if walk.done() and gat.done() and walk.result() and gat.result():
                    saved = len(list(MATRIX.glob("completed-question-*.json")))
                    if saved < 20:
                        evaluate("all-methods", matrix_args, saved + 1)
                if not eligible:
                    break
            for seed in eligible:
                if completed_update(seed) == 50:
                    evaluate(f"paired-s{seed}", ["--policy",seed_dir(seed)/"best.pt","--arms","gnn","ppo"])
                    dest = WORK/f"reward-review-s{seed}"
                    task(f"reward-review-s{seed}", "review_research_rewards.py",
                         [seed_dir(seed),"--out",dest,"--seed",seed], lambda: (dest/"pairs.json").exists())
            evaluate("ranked-baseline", ["--arms","gnn"])
            if walk.result() and gat.result():
                evaluate("all-methods", matrix_args)
        finally:
            stop.set()
            ticker.join()
            status()
    open_reviews = []
    if REVISION != "dense-v1":
        for seed in range(3):
            update = completed_update(seed)
            receipt = seed_dir(seed)/f"update-{update}"/"trajectory-quality"/"completed.json"
            for row in read_json(receipt,{}).get("reviewed",[]):
                if row["selected"] is None:
                    open_reviews.append({"seed":seed,"update":update,"family":row["family"],
                                         "question":row["query"],"attempts":row["attempts"]})
        (WORK/"open-quality-issues.json").write_text(json.dumps(open_reviews,indent=2))
    result = "needs-recovery" if FAILED else "review-required" if open_reviews else "complete"
    event("suite",result)
    target = WORK/("needs-recovery.json" if FAILED else "finished.json")
    target.write_text(json.dumps({"time":stamp(),"status":result,"failures":FAILED,
                                  "remaining_validation_issues":len(open_reviews)}, indent=2))
    if open_reviews:
        with (OUT/"STATUS.md").open("a") as fp:
            fp.write(f"\n{len(open_reviews)} final validation trajectories still need diagnosis. "
                     f"[View remaining cases]({(WORK / 'open-quality-issues.json').relative_to(OUT)})\n")
    if FAILED:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
