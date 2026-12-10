"""Run matched evidence-reading trajectories for each embedding space and its copy control."""

import argparse
import copy
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from run_research import ROOT
from train_research_policy import questions
import torch
from src.research.answerability import load_answerability
from src.research.embedding_context import ARMS, SPACES, run_context_session
from src.research.language import LanguageModel, local_endpoint, object_schema
from src.research.retrieval import Corpus
from src.research.session import render, save_json
from src.research.trajectory_assessment import assess

OUT = ROOT / "agent_outputs/embedding-context-study"
VECTOR_FOLDER = ROOT / "runs/embedding-context-vectors"
MANIFEST = ROOT / "data_examples/research_overnight_20261209.json"
BUDGETS = (5, 10, 15, 20)


def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def prefix_state(state, budget):
    steps = state["steps"][:budget]
    end = len(steps)
    included = {i for step in steps for i in step["evidence_ids"]}
    answer = state["briefs"].get(str(end))
    if answer is None:
        if end != len(state["steps"]):
            raise ValueError("Missing a requested prefix brief")
        answer = state["answer"]
    return dict(state, steps=steps, evidence=[e for e in state["evidence"] if e["evidence_id"] in included],
                answer=answer, read_budget=budget)


def grade_facets(llm, question, answer, evidence):
    facets = question["facets"]
    if not answer["findings"]:
        return [0] * len(facets)
    source_ids = {i for c in answer["findings"] for i in c["refs"]}
    def validate(obj):
        bits = obj["supported"]
        if len(bits) != len(facets) or any(type(x) != int or x not in (0, 1) for x in bits):
            raise ValueError("Invalid facet grades")
        return bits
    return llm.call("Grade each facet of the original question in order. Give a 1 only if a released "
                    "finding correctly addresses the facet and the cited excerpt supplies that detail. "
                    "Give 0 for an unanswered facet, an adjacent application, or unsupported speculation.",
                    {"question":question["query"], "facets":facets, "findings":answer["findings"],
                     "sources":llm.bank([e for e in evidence if e["evidence_id"] in source_ids])},
                    validate, 70, schema=object_schema(supported={"type":"array","minItems":len(facets),
                    "maxItems":len(facets),"items":{"type":"integer","enum":[0,1]}}))


def assess_prefixes(state, question, corpus, llm, extractor, directory):
    for budget in BUDGETS:
        target = directory / f"assessment-{budget}.json"
        if target.is_file():
            continue
        piece = prefix_state(state, budget)
        report = assess(piece, corpus, llm, extractor)
        report["facet_grades"] = grade_facets(llm, question, report["released_answer"], piece["evidence"])
        report["actual_reads"] = len(piece["steps"])
        report["budget"] = budget
        save_json(target, report)


def load_vectors(corpus):
    manifest = json.loads((VECTOR_FOLDER / "manifest.json").read_text())
    if manifest["paper_ids_sha256"] != hashlib.sha256("\n".join(corpus.ids).encode()).hexdigest():
        raise ValueError("Embedding table order differs from research corpus")
    tables = {}
    for method in SPACES:
        p = VECTOR_FOLDER / (method + ".pt")
        if sha(p) != manifest["spaces"][method]["file_sha256"]:
            raise ValueError(f"Embedding fingerprint differs for {method}")
        tables[method] = torch.load(p, weights_only=True, map_location="cpu", mmap=True)
    return tables


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--workers", type=int, default=2)
    p.add_argument("--arms", nargs="+", choices=ARMS, default=ARMS)
    p.add_argument("--assess-only", action="store_true")
    args = p.parse_args()
    os.environ["RESEARCH_RETRIEVAL"] = "grounded-v7"
    torch.set_num_threads(1)
    tests = [q for q in questions(MANIFEST) if q["split"] == "test"]
    corpus = Corpus(ROOT / "data/processed_50k")
    tables = load_vectors(corpus)
    extractor = load_answerability(Path.home()/".cache/graph-research-agent/answerability")
    tokenizer_lock = threading.Lock()
    orig_encode = corpus.encoder.encode
    def encode(texts):
        with tokenizer_lock:
            return orig_encode(texts)
    corpus.encoder.encode = encode
    with local_endpoint() as base:
        def one(index, arm):
            row = tests[index]
            directory = OUT / "test" / arm / f"q{index:02d}"
            directory.mkdir(parents=True, exist_ok=True)
            done = directory / "done.json"
            if done.exists():
                return
            local = copy.copy(corpus)
            local.lexical = copy.copy(corpus.lexical)
            local.lexical.db = sqlite3.connect(Path(database).as_uri()+"?mode=ro&immutable=1", uri=True)
            llm = LanguageModel(base, cache_dir=OUT/"llm-cache")
            llm.model = "research-local"
            start = time.monotonic()
            try:
                cached = directory / "trace.json"
                state = json.loads(cached.read_text()) if cached.exists() else {}
                if state.get("selector") != arm or "stop_reason" not in state:
                    if args.assess_only:
                        raise ValueError("No completed trajectory")
                    state = run_context_session(local, llm, tables, row["query"], arm, BUDGETS, directory)
                    save_json(cached, state)
                assess_prefixes(state, row, local, llm, extractor, directory)
                final = json.loads((directory / "assessment-20.json").read_text())["released_answer"]
                (directory/"released-brief.md").write_text(render(row["query"],final,state["evidence"]))
                save_json(done, {"family":row["family"],"query_index":index,"arm":arm,
                                 "seconds_this_invocation":time.monotonic()-start, "reads":len(state["steps"]),
                                 "trace_sha256":sha(cached)})
                print(f"finished {arm} q{index:02d} ({len(state['steps'])} reads)",flush=True)
            finally:
                llm.session.close()
                local.lexical.db.close()
        database = corpus.lexical.db.execute("PRAGMA database_list").fetchone()[2]
        jobs = [(i,a) for i in range(len(tests)) for a in args.arms]
        # Adjacent paired jobs share cache hits at identical research states.
        failures = []
        with ThreadPoolExecutor(max_workers=args.workers) as workers:
            futures = {workers.submit(one,i,a):(i,a) for i,a in jobs}
            for future in as_completed(futures):
                try:
                    future.result()
                except Exception as e:
                    failures.append([*futures[future],repr(e)])
                    print("failed", failures[-1],flush=True)
        if failures:
            save_json(OUT/"failed-jobs.json",failures)
            raise RuntimeError(f"{len(failures)} jobs need resuming")


if __name__ == "__main__":
    main()
