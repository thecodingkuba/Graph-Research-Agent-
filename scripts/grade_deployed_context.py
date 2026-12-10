"""Score the native paper/graph PPO harness with the same frozen prefix rubric."""
import argparse
import json
import os
from pathlib import Path
import shutil

import torch
from run_embedding_context import OUT, MANIFEST, BUDGETS, assess_prefixes, sha
from train_research_policy import questions
from src.research.answerability import load_answerability
from src.research.language import LanguageModel, local_endpoint
from src.research.retrieval import Corpus
from src.research.session import save_json, render


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--available-only",action="store_true")
    args=p.parse_args()
    torch.set_num_threads(1)
    os.environ["RESEARCH_RETRIEVAL"]="grounded-v7"
    qs=[q for q in questions(MANIFEST) if q["split"]=="test"]
    pending=[]
    for i,q in enumerate(qs):
        for arm,source in (("deployed-ppo","ppo"),("deployed-ranked","gnn")):
            d=OUT/"test"/arm/f"q{i:02d}"
            if (d/"done.json").is_file():
                continue
            old=OUT/"deployed-comparison"/f"q{i}-{source}"
            if not (old/"elapsed.json").is_file():
                if args.available_only:
                    continue
                raise ValueError(f"Native harness still needs {old.name}")
            pending.append((i,q,arm,d,old))
    if not pending:
        return
    corpus=Corpus(OUT.parents[1]/"data/processed_50k")
    extractor=load_answerability(Path.home()/".cache/graph-research-agent/answerability")
    with local_endpoint() as base:
        llm=LanguageModel(base,cache_dir=OUT/"llm-cache")
        for i,q,arm,d,old in pending:
            d.mkdir(parents=True,exist_ok=True)
            source=old/"trace.json"
            state=json.loads(source.read_text())
            if state["query"]!=q["query"] or state["selector"]!=("ppo" if arm=="deployed-ppo" else "rank"):
                raise ValueError("Mismatched native harness trace")
            shutil.copyfile(source,d/"trace.json")
            assess_prefixes(state,q,corpus,llm,extractor,d)
            rep=json.loads((d/f"assessment-{max(BUDGETS)}.json").read_text())
            (d/"released-brief.md").write_text(render(q["query"],rep["released_answer"],state["evidence"]))
            save_json(d/"done.json",dict(arm=arm,query_index=i,family=q["family"],reads=len(state["steps"]),
                     trace_sha256=sha(source),seconds_this_invocation=json.loads((old/"elapsed.json").read_text())))
            print(f"scored {arm} q{i:02d}",flush=True)
        llm.session.close()


if __name__=="__main__":
    main()
