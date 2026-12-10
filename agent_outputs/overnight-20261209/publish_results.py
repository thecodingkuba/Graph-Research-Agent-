"""Publish the completed December 9 experiment from a private checkout, then verify the remote ref."""

import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess

RUN = Path("agent_outputs/overnight-20261209")
TAG = "overnight_20261209_"
MAIN = "main"
FALLBACK = "results/overnight-20261209"
RECEIPT = "publication-receipt.json"


def git(repo, *args, check=True):
    return subprocess.run(["git", "-C", str(repo), *args], check=check, text=True, capture_output=True)


def read(path):
    return json.loads(path.read_text())


def write(path, record):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(record, indent=2) + "\n")
    tmp.replace(path)


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def completed(source):
    config = read(source / RUN / "active-retrieval.json")
    experiment = config["protocol"] + "_" + config["reward"]
    revision = source / RUN / "revisions" / experiment
    marker = revision / "finished.json"
    if not marker.exists():
        return None
    finish = read(marker)
    if finish["status"] not in ("complete", "review-required") or finish["failures"]:
        return None
    for seed in config["seeds"]:
        directory = source / "runs" / f"{TAG}{experiment}_ppo_s{seed}"
        if len(read(directory / "history.json")) != config["updates_per_seed"]:
            raise ValueError(f"Incomplete PPO history for seed {seed}")
        for name in (
            "best.pt",
            "last.pt",
            f"update-{config['updates_per_seed']}/trajectory-quality/completed.json",
        ):
            if not (directory / name).is_file():
                raise FileNotFoundError(directory / name)
    evaluations = ["ranked-baseline", "all-methods", *(f"paired-s{s}" for s in config["seeds"])]
    for name in evaluations:
        for result in ("usage.json", "trajectory-audit/summary.json"):
            if not (revision / name / result).is_file():
                raise FileNotFoundError(revision / name / result)
    for path in (
        source / "runs/overnight_20261209_gat50k/fit-complete.json",
        source / "runs/research_deepwalk_50k_20261209.pt",
    ):
        if not path.is_file():
            raise FileNotFoundError(path)
    return experiment, finish


def artifacts(source):
    roots = [
        source / RUN,
        *(source / "agent_outputs/research_runs").glob("persistent-memory*"),
        *(source / "runs").glob(TAG + "*"),
    ]
    for root in roots:
        if not root.is_dir():
            continue
        for directory, folders, files in os.walk(root):
            folders[:] = [
                f
                for f in folders
                if "cache" not in f.lower()
                and f not in ("responses", "logs", "__pycache__")
                and not f.startswith(".")
            ]
            for filename in sorted(files):
                path = Path(directory) / filename
                if path.is_symlink() or filename in (RECEIPT, "publication-status.json"):
                    continue
                if path.suffix in (".json", ".jsonl", ".md", ".sha256") or filename in (
                    "model.pt",
                    "best.pt",
                    "last.pt",
                    "selector.pt",
                    "trainer-before-scoped-reward.py",
                ):
                    yield path.relative_to(source)
    yield Path("runs/research_deepwalk_50k_20261209.pt")


def sync_protocol(source, checkout, config):
    research = Path("src/research")
    groups = [
        (
            "protocol_sha256",
            [research / f for f in ("language.py", "lexical.py", "retrieval.py", "session.py", "policy.py")]
            + [Path("scripts/train_research_policy.py")],
            True,
        ),
        (
            "reviewer_sha256",
            [research / f for f in ("quality.py", "review_navigation.py", "recovery.py")],
            False,
        ),
        ("reward_sha256", [research / "reward.py"], False),
    ]

    def digest(root, files, include_names):
        h = sha256()
        for f in files:
            if include_names:
                h.update(f.name.encode())
            h.update((root / f).read_bytes())
        return h.hexdigest()

    for key, files, include_names in groups:
        if digest(checkout, files, include_names) == config[key]:
            continue
        if digest(source, files, include_names) != config[key]:
            raise ValueError(f"Could not locate the source matching the completed run's {key}")
        for f in files:
            shutil.copyfile(source / f, checkout / f)
        git(checkout, "add", "--", *map(str, files))


def summary(checkout, experiment, finish):
    rev = "revisions/" + experiment
    active = read(checkout / RUN / "active-retrieval.json")
    lines = [
        "# Overnight research-agent results",
        "",
        f"Run status: **{finish['status']}**.",
        "",
        "| PPO seed | Updates | Training decisions | Best automated validation coverage |",
        "|---|---:|---:|---:|",
    ]
    for seed in active["seeds"]:
        run = TAG + experiment + f"_ppo_s{seed}"
        history = read(checkout / "runs" / run / "history.json")
        best = max(row["validation_coverage"] for row in history)
        lines.append(
            f"| [{seed}](../../runs/{run}/history.json) | {len(history)} | "
            f"{sum(row['decisions'] for row in history):,} | {best:.3f} |"
        )
    lines += [
        "",
        f"The runner recorded {finish['remaining_validation_issues']} unresolved validation cases. "
        "The coverage values above are automated. The held-out packets are available for independent grading.",
        "",
        f"[All-method comparison]({rev}/all-methods) · [Open validation cases]({rev}/open-quality-issues.json) "
        "· [Run protocol](RUN.md) · [Trajectory review](trajectory-review/REPORT.md)",
    ]
    (checkout / RUN / "RESULTS.md").write_text("\n".join(lines) + "\n")


def package(source, checkout, experiment, finish):
    sync_protocol(source, checkout, read(source / RUN / "active-retrieval.json"))
    counts = {}
    for rel in artifacts(source):
        dest = checkout / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / rel, dest)
        counts[rel.suffix] = counts.get(rel.suffix, 0) + 1
    summary(checkout, experiment, finish)
    write(
        checkout / RUN / "publication-manifest.json",
        {
            "experiment": experiment,
            "suite": finish,
            "files_by_extension": counts,
            "source_commit": git(checkout, "rev-parse", "HEAD").stdout.strip(),
            "contents": "Final metrics, training and evaluation trajectories, review packets and model checkpoints.",
        },
    )
    # This checkout contains only the captured code and the explicitly copied outputs.
    git(checkout, "add", "-f", "--", str(RUN), "agent_outputs/research_runs", "runs")
    git(checkout, "commit", "-m", f"Publish overnight research-agent results ({finish['status']})")
    return git(checkout, "rev-parse", "HEAD").stdout.strip()


def contains(checkout, commit, ref):
    return git(checkout, "merge-base", "--is-ancestor", commit, ref, check=False).returncode == 0


def push(checkout, commit):
    git(checkout, "fetch", "--prune", "origin")
    for branch in (MAIN, FALLBACK):
        ref = f"refs/remotes/origin/{branch}"
        exists = git(checkout, "show-ref", "--verify", "--quiet", ref, check=False).returncode == 0
        if exists and contains(checkout, commit, ref):
            return branch
        git(checkout, "switch", "--detach", commit)
        if exists and not contains(checkout, ref, commit):
            merge = git(checkout, "merge", "--no-edit", ref, check=False)
            if merge.returncode:
                git(checkout, "merge", "--abort", check=False)
                if branch == MAIN:
                    continue
                raise RuntimeError(f"Could not merge the remote results branch: {merge.stderr}")
        result = git(checkout, "push", "--porcelain", "origin", f"HEAD:refs/heads/{branch}", check=False)
        if result.returncode:
            # A protected main can still receive the complete run on a results branch.
            message = (result.stdout + result.stderr).lower()
            if branch == MAIN and any(
                s in message for s in ("protected branch", "repository rule", "pull request")
            ):
                continue
            raise RuntimeError(result.stderr or result.stdout)
        git(checkout, "fetch", "origin", f"refs/heads/{branch}:{ref}")
        if contains(checkout, commit, ref):
            return branch
        raise RuntimeError("The remote ref did not verify after push")
    raise RuntimeError("No publication branch was available")


def publish(source, state):
    checkout = state / "checkout"
    receipt = state / RECEIPT
    if receipt.exists():
        if not (source / RUN / RECEIPT).exists():
            write(source / RUN / RECEIPT, read(receipt))
        return
    complete = completed(source)
    if not complete:
        # Check unattended credentials once, in the same environment that will publish.
        probe = state / "remote-check.json"
        if not probe.exists():
            git(checkout, "fetch", "origin", "refs/heads/main:refs/remotes/origin/main")
            git(checkout, "push", "--dry-run", "origin", "refs/remotes/origin/main:refs/heads/main")
            write(probe, {"checked": now()})
        write(state / "status.json", {"state": "waiting for completed run", "checked": now()})
        return
    experiment, finish = complete
    marker = state / "result-commit.json"
    if not marker.exists():
        # Recover a successful local commit if the process exited before saving its receipt.
        local = git(checkout, "show", "HEAD:" + str(RUN / "publication-manifest.json"), check=False)
        if local.returncode == 0 and json.loads(local.stdout)["experiment"] == experiment:
            commit = git(checkout, "rev-parse", "HEAD").stdout.strip()
        else:
            commit = package(source, checkout, experiment, finish)
        write(marker, {"experiment": experiment, "commit": commit})
    record = read(marker)
    if record["experiment"] != experiment:
        raise ValueError("The saved publication commit belongs to a different experiment")
    branch = push(checkout, record["commit"])
    remote_tip = git(checkout, "rev-parse", f"refs/remotes/origin/{branch}").stdout.strip()
    result = {
        **record,
        "branch": branch,
        "remote_tip": remote_tip,
        "verified": now(),
        "suite": finish["status"],
    }
    write(receipt, result)
    write(source / RUN / RECEIPT, result)
    write(state / "status.json", {"state": "pushed and verified", **result})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("state", type=Path)
    args = parser.parse_args()
    try:
        publish(args.source, args.state)
    except Exception as error:
        detail = getattr(error, "stderr", "") or str(error)
        write(
            args.state / "status.json",
            {"state": "retry pending", "checked": now(), "detail": detail[-2000:]},
        )
        raise
