"""Export the five aligned 50k embedding spaces for the matched agent comparison."""
import hashlib
import json
import os
from pathlib import Path

from run_research import ROOT
import torch
from src.research.retrieval import Corpus
from src.research.session import save_json

FOLDER = ROOT / "runs/embedding-context-vectors"
MODELS = {"mlp": "mlp_deg_s0", "sage": "sage_deg_knn100_s0", "gat": "overnight_20261209_gat50k"}


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    os.environ["RESEARCH_RETRIEVAL"] = "grounded-v7"
    torch.set_num_threads(2)
    FOLDER.mkdir(parents=True, exist_ok=True)
    corpus = Corpus(ROOT / "data/processed_50k", walk_file=ROOT / "runs/research_deepwalk_50k_20261209.pt")
    config = {"paper_ids_sha256": hashlib.sha256("\n".join(corpus.ids).encode()).hexdigest(),
              "cutoff": corpus.cutoff, "papers": len(corpus.ids), "spaces": {}}
    for name in ("scibert","deepwalk",*MODELS):
        if name in MODELS:
            path = ROOT / "runs" / MODELS[name]
            corpus._load_model(path)
            vec, source = corpus.graph, path / "model.pt"
        elif name == "scibert":
            vec, source = corpus.x, ROOT / "data/processed_50k/graph.pt"
        else:
            vec, source = corpus.walk, ROOT / "runs/research_deepwalk_50k_20261209.pt"
        if vec.shape[0] != len(corpus.ids) or not torch.isfinite(vec).all():
            raise ValueError(f"Invalid embedding table for {name}")
        target = FOLDER / (name+".pt")
        tmp = target.with_suffix(".tmp")
        torch.save(vec.contiguous(), tmp)
        tmp.replace(target)
        config["spaces"][name] = {"file_sha256": digest(target), "source_sha256": digest(source),
                                  "dimension": vec.shape[1], "source": str(source.relative_to(ROOT))}
        print(name, vec.shape, flush=True)
    save_json(FOLDER / "manifest.json", config)


if __name__ == "__main__":
    main()
