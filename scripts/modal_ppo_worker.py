"""Private, time-limited Modal workers for real research-agent episodes."""

import concurrent.futures
import copy
import hashlib
import io
import os
import re
import sqlite3
import subprocess
import sys
import tarfile
import tempfile
import time
from pathlib import Path

import modal

app = modal.App("graph-agent-ppo-timing")
inputs = modal.Volume.from_name("graph-agent-20261209-inputs")
release = "llama-b13093-bin-ubuntu-cuda-12.8-x64.tar.gz"
digest = "df4d8ed97bba7f3f764beeededf75c8af5cad463e32c061e7cb3a25d614cb418"
base_image = (
    modal.Image.from_registry("nvidia/cuda:12.8.1-runtime-ubuntu24.04", add_python="3.12")
    .apt_install("curl", "ca-certificates", "libgomp1", "libssl3t64")
    .run_commands(
        f"curl --fail --location --retry 2 --max-time 180 https://github.com/ggml-org/llama.cpp/releases/download/b13093/{release} -o /tmp/llama.tar.gz",
        f"echo '{digest}  /tmp/llama.tar.gz' | sha256sum -c -",
        "mkdir -p /opt/llama && tar xzf /tmp/llama.tar.gz -C /opt/llama --strip-components=1 && rm /tmp/llama.tar.gz",
        "test -x /opt/llama/llama-server",
    )
    .pip_install("torch==2.15.0", index_url="https://download.pytorch.org/whl/cpu")
    .pip_install(
        "transformers==5.22.2",
        "torch-geometric==2.8.1",
        "numpy==2.5.4",
        "pandas==3.1.1",
        "pyarrow==26.0.1",
        "requests",
    )
    .env(
        {
            "OMP_NUM_THREADS": "1",
            "OPENBLAS_NUM_THREADS": "1",
            "MKL_NUM_THREADS": "1",
            "RAYON_NUM_THREADS": "1",
            "TOKENIZERS_PARALLELISM": "false",
            "HF_HUB_OFFLINE": "1",
            "RESEARCH_RETRIEVAL": "grounded-v7",
        }
    )
)
root = Path(__file__).resolve().parents[1]
image = base_image
if modal.is_local():
    image = image.add_local_dir(root / "src", "/opt/project/src", ignore=["**/__pycache__/**", "**/*.pyc"])
    for filename in ("train_research_policy.py", "run_research.py", "review_read_abstracts.py"):
        image = image.add_local_file(root / "scripts" / filename, "/opt/project/scripts/" + filename)


def stage_inputs():
    """Stage only immutable local research assets into a fresh Modal volume."""
    cache = Path.home() / ".cache/graph-research-agent"
    scibert = (
        Path.home()
        / ".cache/huggingface/hub/models--allenai--scibert_scivocab_uncased/snapshots/24f92d32b1bfb0bcaf9ab193ff3ad01e87732fc1"
    )
    sources = {
        "/qwen.gguf": cache / "qwen.gguf",
        **{f"/scibert/{f}": scibert / f for f in ("config.json", "vocab.txt", "pytorch_model.bin")},
        **{f"/data/{f}": root / "data/processed_50k" / f for f in ("graph.pt", "papers.parquet")},
        **{f"/sage/{f}": root / "runs/sage_deg_knn100_s0" / f for f in ("config.json", "model.pt")},
        **{f"/bm25/{f.name}": f for f in (cache / "bm25").glob("v1-2024-*.db")},
    }
    if sum(name.startswith("/bm25/") for name in sources) != 1:
        raise ValueError("Expected one BM25 index for the 2024 snapshot")
    volume = modal.Volume.from_name("graph-agent-20261209-inputs", create_if_missing=True)
    existing = {"/" + entry.path.lstrip("/") for entry in volume.listdir("/", recursive=True)}
    pending = [(name, path.resolve(strict=True)) for name, path in sources.items() if name not in existing]
    with tempfile.TemporaryDirectory() as tmp:
        for seed in range(3):
            name = f"/seed-caches/{seed}.tar.gz"
            if name in existing:
                continue
            directory = root / f"runs/overnight_20261209_grounded-v7_scoped-v2_ppo_s{seed}/llm-cache"
            path = Path(tmp) / f"{seed}.tar.gz"
            with tarfile.open(path, "w:gz", compresslevel=1) as archive:
                for cached in sorted(directory.glob("*.json")):
                    if re.fullmatch(r"[0-9a-f]{64}\.json", cached.name):
                        archive.add(cached, arcname=cached.name)
            pending.append((name, path))
        if pending:
            with volume.batch_upload() as batch:
                for name, path in pending:
                    batch.put_file(path, name)


def prepare(*, confirmatory=False):
    import torch

    sys.path[:0] = ["/opt/project", "/opt/project/scripts"]
    from src.data.embeddings import SciBertEncoder
    from src.research.retrieval import Corpus

    torch.set_num_threads(1)
    bm_dir = Path.home() / ".cache/graph-research-agent/bm25"
    bm_dir.mkdir(parents=True, exist_ok=True)
    db_dir = Path("/inputs/confirm/bm25" if confirmatory else "/inputs/bm25")
    for db in db_dir.glob("*.db"):
        dest = bm_dir / db.name
        if not dest.exists():
            dest.symlink_to(db)
    encoder = SciBertEncoder(model_name="/inputs/scibert", device="cpu")
    if confirmatory:
        folder = Path("/inputs/confirm/litsearch")
        corpus = Corpus(folder, encoder=encoder, cutoff=2024)
        corpus.graph = torch.load(folder / "sage-vectors.pt", weights_only=True)
        corpus.paper_index = corpus.papers.set_index("openalex_id", verify_integrity=True)
        if corpus.graph.shape[0] != len(corpus.ids):
            raise ValueError("Graph features must align with corpus rows")
    else:
        corpus = Corpus(Path("/inputs/data"), checkpoint=Path("/inputs/sage"), encoder=encoder)
    # The Rust tokenizer mutates its truncation/padding settings internally.
    import threading

    lock = threading.Lock()
    encode = encoder.encode

    def locked_encode(texts):
        with lock:
            return encode(texts)

    encoder.encode = locked_encode
    return corpus


@app.function(
    image=image,
    volumes={"/inputs": inputs},
    cpu=(2, 2),
    memory=(8192, 8192),
    timeout=180,
    retries=0,
    max_containers=1,
)
def check_inputs(extra_hashes=None):
    frozen = {
        "/inputs/qwen.gguf": "626b4a6678b86442240e33df819e00132d3ba7dddfe1cdc4fbb18e0a9615c62d",
        "/inputs/data/graph.pt": "d1ce465f3d9a8b2d013778a0bdf0084db33af5d26763064e18c2505b54bf415e",
        "/inputs/data/papers.parquet": "3e12a1ec4702a69a1c8f4b7f96d0c6f8264eb3da1951b182616e14373fefd575",
        "/inputs/sage/model.pt": "310109b68e2f50fbe37057290b0232eb471a62ffb75c1c0068319118943bfb7c",
    }
    frozen.update(extra_hashes or {})
    for name, wanted in frozen.items():
        with open(name, "rb") as fp:
            if hashlib.file_digest(fp, "sha256").hexdigest() != wanted:
                raise ValueError(f"Frozen input digest mismatch for {name}")
    corpus = prepare()
    from src.research.quality import protocol_digest

    return {
        "papers": len(corpus.ids),
        "dimension": len(corpus.encode("persistent memory")),
        "protocol_sha256": protocol_digest(),
    }


def evaluate_trace(corpus, job, model, llm, directory):
    from src.research.answerability import load_answerability
    from src.research.session import run_session
    from src.research.title_reranker import RerankedCorpus, load_reranker
    from src.research.trajectory_assessment import assess, direct_finding

    extractor = load_answerability("/inputs/answerability")
    if job["kind"] == "control":
        finding = {"text": job["finding"], "refs": [1]}
        grade = direct_finding(
            job["query"], finding, {1: {"title": job["title"], "excerpt": job["excerpt"]}}, llm, extractor
        )
        return {"job_id": job["id"], "grade": grade}
    if job.get("trace"):
        state = job["trace"]
    else:
        if job["rerank"]:
            corpus = RerankedCorpus(corpus, load_reranker("/inputs/title-reranker"))
        state, _ = run_session(
            corpus,
            llm,
            job["query"],
            "gnn",
            20,
            policy=model if job["arm"] == "ppo" else None,
            fixed_budget=True,
            seed=job["seed"],
            output=directory,
        )
    return {"job_id": job["id"], "trace": state, "assessment": assess(state, corpus, llm, extractor)}


def episode(corpus, job, weights, base):
    from dataclasses import asdict

    import torch
    from train_research_policy import validation_coverage

    from src.research.policy import Selector
    from src.research.reward import ScopedRewardModel
    from src.research.session import run_session

    clone = copy.copy(corpus)
    clone.lexical = copy.copy(corpus.lexical)
    db = next(Path("/inputs/confirm/bm25" if job.get("kind") == "confirmatory" else "/inputs/bm25").glob("*.db"))
    clone.lexical.db = sqlite3.connect(db.as_uri() + "?mode=ro&immutable=1", uri=True)
    # Give each independently scheduled rollout a recorded reproducible action stream.
    gen = torch.Generator().manual_seed(job.get("action_seed", job["seed"]))

    class Policy(Selector):
        def forward(self, features):
            dist, value = super().forward(features)
            dist.sample = lambda: torch.multinomial(dist.probs, 1, generator=gen).squeeze(0)
            return dist, value

    namespace = job["id"] if job.get("panel") == "regrade" else str(job["seed"])
    llm = ScopedRewardModel(base, cache_dir=Path("/tmp/research-llm-cache") / namespace)
    try:
        with tempfile.TemporaryDirectory() as scratch:
            directory = Path(scratch)
            if job.get("kind") == "online-native":
                from src.research.online_study import collect_native
                return collect_native(clone, job, weights, llm, gen)
            if job.get("panel") == "regrade":
                from src.research.confirmatory import regrade
                return regrade(clone, job, llm)
            if job.get("kind") == "confirmatory":
                from src.research.confirmatory import run
                return run(clone, job, weights, llm)
            if job.get("search_phase"):
                from src.research.search_rollout import research_rollout

                return research_rollout(clone, job, weights, llm, directory, gen)
            model = Policy().eval()
            model.load_state_dict(torch.load(io.BytesIO(weights), weights_only=True))
            if job.get("kind"):
                return evaluate_trace(clone, job, model, llm, directory)
            state, trajectory = run_session(
                clone,
                llm,
                job["query"],
                "gnn",
                20,
                policy=model,
                train=job["train"],
                fixed_budget=not job["train"],
                seed=job["seed"],
                output=directory,
            )
            out = {"job": job, "trace": state}
            if job["train"]:
                buf = io.BytesIO()
                torch.save(
                    {
                        "query": job["query"],
                        "torch_rng": gen.get_state(),
                        "decisions": [asdict(d) for d in trajectory],
                    },
                    buf,
                )
                out["experience"] = buf.getvalue()
            else:
                out["coverage"] = validation_coverage(llm, state, job["facets"])
                out["brief"] = (directory / "brief.md").read_text()
            return out
    finally:
        clone.lexical.db.close()
        llm.session.close()


@app.function(
    image=image,
    gpu="L40S",
    volumes={"/inputs": inputs},
    cpu=(2, 2),
    memory=(8192, 16384),
    max_containers=8,
    timeout=600,
    startup_timeout=90,
    scaledown_window=8,
)
def collect(jobs, weights, deadline):
    """One call owns one GPU. Each finished episode streams home before the next barrier."""
    import threading

    import requests

    start = time.time()
    if deadline <= start + 8:
        return
    # Wall deadline survives coordinator disconnection. No detached worker or public endpoint.
    kill_timer = threading.Timer(max(1, min(595, deadline - start)), lambda: os._exit(124))
    kill_timer.daemon = True
    kill_timer.start()
    env = dict(os.environ)
    env["LD_LIBRARY_PATH"] = "/opt/llama:" + env.get("LD_LIBRARY_PATH", "")
    slots = min(12, len(jobs))
    log = tempfile.TemporaryFile(mode="w+")  # noqa: SIM115 -- closed with the server process
    proc = subprocess.Popen(
        [
            "/opt/llama/llama-server",
            "-m",
            "/inputs/qwen.gguf",
            "-ngl",
            "99",
            "--host",
            "127.0.0.1",
            "--port",
            "18946",
            "--alias",
            "research-local",
            "-lv",
            "5",
            "--cache-ram",
            "0",
            "--ctx-checkpoints",
            "0",
            "--metrics",
            "--parallel",
            str(slots),
            "-c",
            str(16384 * slots),
            "--threads",
            "2",
        ],
        env=env,
        stdout=log,
        stderr=log,
    )
    try:
        study = jobs[0].get("kind") == "confirmatory"
        corpus = prepare(confirmatory=study)
        if study and any(j.get("panel") == "regrade" for j in jobs):
            with tarfile.open("/inputs/confirm/regrade-inputs.tar") as archive:
                archive.extractall("/tmp/frozen-answers", filter="data")
        if study and any(j.get("panel") == "secondary" for j in jobs):
            import torch
            corpus.study_surfaces = {label: torch.load(Path("/inputs/confirm/litsearch") / (label + "-vectors.pt"), weights_only=True)
                                     for label in ("mlp", "gat", "walk")}
        from src.research.quality import protocol_digest

        if len(corpus.ids) != (64183 if study else 50000) or protocol_digest() != jobs[0]["protocol_sha256"]:
            raise ValueError("Cloud corpus or protocol does not match checkpoint")
        while True:
            if proc.poll() is not None:
                log.seek(0)
                raise RuntimeError("llama-server exited: " + log.read()[-3200:])
            try:
                if requests.get("http://127.0.0.1:18946/health", timeout=1).ok:
                    break
            except requests.ConnectionError:
                pass
            time.sleep(0.2)
        boot = os.pread(log.fileno(), min(os.fstat(log.fileno()).st_size, 500000), 0).decode(errors="replace")
        offload = re.findall(r"offloaded (\d+)/(\d+) layers to GPU", boot)
        if not offload or int(offload[-1][0]) == 0 or offload[-1][0] != offload[-1][1]:
            raise RuntimeError("Could not confirm full GPU offload: " + boot[-2200:])
        for seed in (() if study or jobs[0].get("kind") == "online-native" else weights):
            archive = Path(f"/inputs/seed-caches/{seed}.tar.gz")
            if archive.exists():
                target = Path("/tmp/research-llm-cache") / str(seed)
                target.mkdir(parents=True, exist_ok=True)
                with tarfile.open(archive, "r:gz") as cache:
                    cache.extractall(target, filter="data")
        if any(j.get("kind") and j["kind"] != "online-native" for j in jobs):
            from src.research.answerability import load_answerability

            load_answerability("/inputs/answerability")
        if study or jobs[0].get("kind") == "online-native":
            from src.research.search_selector import load_search_encoder
            load_search_encoder("/inputs/title-reranker")
        if study or any(j.get("rerank") for j in jobs):
            from src.research.title_reranker import load_reranker

            load_reranker("/inputs/title-reranker")
        yield {"ready": time.time(), "start": start, "offloaded_layers": offload[-1][0], "slots": slots}
        with concurrent.futures.ThreadPoolExecutor(max_workers=slots) as pool:
            futures = {
                pool.submit(episode, corpus, j, weights[j.get("weights_key", j["seed"])], "http://127.0.0.1:18946/v1"): j
                for j in jobs
            }
            pending = set(futures)
            heartbeat = time.monotonic()
            while pending:
                finished, pending = concurrent.futures.wait(
                    pending, timeout=15, return_when=concurrent.futures.FIRST_COMPLETED
                )
                if time.monotonic() - heartbeat >= 15:
                    try:
                        metrics = requests.get("http://127.0.0.1:18946/metrics", timeout=2).text
                    except requests.RequestException:
                        metrics = ""
                    counters = {
                        k: float(v)
                        for k, v in re.findall(
                            r"^llamacpp:(prompt_tokens_total|tokens_predicted_total|requests_processing) ([.\d]+)",
                            metrics,
                            re.MULTILINE,
                        )
                    }
                    yield {"heartbeat": time.time(), "pending": len(pending), "inference": counters}
                    heartbeat = time.monotonic()
                for f in finished:
                    try:
                        yield f.result()
                    except Exception as err:  # noqa: BLE001 -- retain other independent rollout results
                        yield {"error": repr(err), "job": futures[f]}
    finally:
        proc.terminate()
        try:
            proc.wait(3)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
        log.close()
        kill_timer.cancel()


if __name__ == "__main__":
    stage_inputs()
