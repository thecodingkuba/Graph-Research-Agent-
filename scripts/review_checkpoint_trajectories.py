"""Review two validation families per PPO update; preserve independent test outcomes."""

import argparse
from pathlib import Path
import json
import os
import torch
from run_research import ROOT, load_selector
from src.research.retrieval import Corpus
from src.research.quality import audit, navigation, problems, review_and_retry
from src.research.language import LanguageModel, local_endpoint
from src.research.session import save_json


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("run", type=Path)
    p.add_argument("update", type=int)
    args = p.parse_args()
    cfg = json.loads((args.run / "config.json").read_text())
    folder = args.run / f"update-{args.update}"
    data = json.loads(Path(cfg["questions"]).read_text())
    val = [x for x in data if x["split"] == "val"]
    families = list(dict.fromkeys(x["family"] for x in val))
    offset = (args.update - 1) * 2
    selected = [families[i % len(families)] for i in range(offset, offset + min(2, len(families)))]
    previous = args.run / f"update-{args.update - 1}" / "trajectory-quality" / "completed.json"
    revisit = []
    if previous.is_file():
        revisit = [
            r["val_index"]
            for r in json.loads(previous.read_text())["reviewed"]
            if r.get("selected") != "original"
        ]
    out = folder / "trajectory-quality"
    out.mkdir(exist_ok=True)
    torch.set_num_threads(2)
    os.environ["RESEARCH_RETRIEVAL"] = cfg["retrieval_protocol"]
    corpus = Corpus(
        Path(cfg["data_dir"]), checkpoint=ROOT / "runs/sage_deg_knn100_s0", cutoff=cfg["cutoff"]
    )
    policy = load_selector(folder / "selector.pt")
    reviewed = []
    with local_endpoint() as base:
        llm = LanguageModel(base, cache_dir=out / "llm-cache")
        planned = []
        screenings = []
        for i, item in enumerate(val):
            state = json.loads((folder / f"val-{i}" / "trace.json").read_text())
            if state["query"] != item["query"] or state.get("training"):
                raise ValueError("Expected the saved validation question")
            quick = audit(state, corpus, llm, grade_reads=False)
            route = navigation(state, llm)
            issues = problems(state, quick, route)
            screenings.append(
                {"val_index": i, "family": item["family"], "navigation": route, "issues": issues}
            )
            if issues:
                planned.append(i)
        save_json(out / "all-validation.json", screenings)
        for family in selected:
            indices = [i for i, x in enumerate(val) if x["family"] == family]
            planned.append(indices[((args.update - 1) // len(families)) % len(indices)])
        for i in dict.fromkeys(planned + revisit):
            family = val[i]["family"]
            state = json.loads((folder / f"val-{i}/trace.json").read_text())
            if (
                state["training"]
                or state["query"] != val[i]["query"]
                or state["retrieval_protocol"] != corpus.protocol
            ):
                raise ValueError("Validation trace identity mismatch")
            report = review_and_retry(state, corpus, llm, out / f"val-{i}", policy)
            reviewed.append({"val_index": i, "family": family, "query": state["query"], **report})
    save_json(out / "completed.json", {"update": args.update, "reviewed": reviewed})
    print([(r["family"], r["status"]) for r in reviewed])


if __name__ == "__main__":
    main()
