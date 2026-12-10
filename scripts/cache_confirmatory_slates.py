"""Build native training features on frozen, title-disjoint query slates; never inject missed targets."""

import hashlib, json, os, sys
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from torch.nn import functional as F
from torch_geometric.data import Data

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.data.embeddings import SciBertEncoder
from src.research.retrieval import Corpus
from src.research.search_selector import SearchEncoder, SearchCorpus
from build_search_training import key
from prepare_litsearch_study import CACHE

RUN = ROOT / "runs/confirmatory-20261209"
OUT = ROOT / "agent_outputs/confirmatory-20261209"
SCIBERT = (
    Path.home()
    / ".cache/huggingface/hub/models--allenai--scibert_scivocab_uncased/snapshots/24f92d32b1bfb0bcaf9ab193ff3ad01e87732fc1"
)
MINILM = Path.home() / ".cache/graph-research-agent/title-reranker"


def read(p):
    return json.loads(p.read_text())


def dump(p, obj):
    p.write_text(json.dumps(obj, indent=2) + "\n")


class FixedEncoder:
    def __init__(self, texts, arr):
        self.vec = dict(zip(texts, arr, strict=True))

    def encode(self, texts):
        return np.stack([self.vec[t] for t in texts])


def encode_queries(qs):
    path = RUN / "native-query-vecs.npy"
    if not path.exists():
        m = SciBertEncoder(str(SCIBERT), device="mps")
        a = []
        for i in range(0, len(qs), 32):
            a.append(m.encode(qs[i : i + 32]))
        np.save(path, np.concatenate(a))
    return np.load(path)


def graph_input():
    directory = RUN / "litsearch"
    p = pd.read_parquet(directory / "papers.parquet")
    data = Data(
        x=torch.from_numpy(np.load(RUN / "papers-vectors.npy")),
        year=torch.tensor(p.year.to_numpy(), dtype=torch.long),
        edge_index=torch.from_numpy(np.load(directory / "edges.npy")),
        num_nodes=len(p),
    )
    torch.save(data, directory / "graph.pt")


def native():
    torch.set_num_threads(2)
    os.environ["RESEARCH_RETRIEVAL"] = "grounded-v7"
    rows = read(OUT / "native-source-queries.json")
    questions = [r["query"] for r in rows]
    c = Corpus(
        ROOT / "data/processed_50k",
        checkpoint=ROOT / "runs/sage_deg_knn100_s0",
        encoder=FixedEncoder(questions, encode_queries(questions)),
    )
    pos = {sp: {g for r in rows if r["split"] == sp for g in r["gold"]} for sp in ("train", "val")}
    ext = pd.read_parquet(CACHE / "query.parquet")
    gids = {int(g) for arr in ext.corpusids for g in arr}
    titles = pd.read_parquet(RUN / "litsearch/papers.parquet", columns=["corpusid", "title"])
    blocked = {key(r.title) for r in titles.itertuples() if r.corpusid in gids}

    # Partition every candidate paper, not just the positive labels. Training and validation use disjoint slates.
    def split(i):
        pid = c.ids[i]
        if pid in pos["train"]:
            return "train"
        if pid in pos["val"]:
            return "val"
        return (
            "val"
            if hashlib.sha256(("candidate|" + key(c.titles[i])).encode()).hexdigest()[:2] < "26"
            else "train"
        )

    assign = {
        sp: {i for i in c.eligible if key(c.titles[i]) not in blocked and split(i) == sp}
        for sp in ("train", "val")
    }
    # Remove alternate records with identical titles across the two partitions.
    common = {key(c.titles[i]) for i in assign["train"]} & {key(c.titles[i]) for i in assign["val"]}
    for sp in assign:
        assign[sp] = {i for i in assign[sp] if key(c.titles[i]) not in common}
    text = SearchEncoder(MINILM, "mps")
    for split_name in ("train", "val"):
        c.eligible = assign[split_name]
        c.text_order.cache_clear()
        examples = [r for r in rows if r["split"] == split_name]
        tensors = []
        gains = []
        mask = []
        ids = []
        for n, r in enumerate(examples):
            anchors = c.anchors_for(r["query"])
            s = c.shortlist(r["query"], r["query"], anchors, set(), "gnn", np.random.default_rng(224))
            wrap = SearchCorpus(c, text)
            x = wrap.features(r["query"], r["query"], s, set(), 1.0)
            nvalid = len(s.nodes)
            assert 1 <= nvalid <= 50
            tensors.append(F.pad(x, (0, 0, 0, 50 - nvalid)).half())
            targets = torch.tensor([float(c.ids[i] in r["gold"]) for i in s.nodes])
            gains.append(F.pad(targets, (0, 50 - nvalid)))
            mask.append(torch.arange(50) < nvalid)
            ids.append([c.ids[i] for i in s.nodes])
            if n % 100 == 0:
                print(split_name, n, flush=True)
        torch.save(
            dict(
                x=torch.stack(tensors),
                y=torch.stack(gains),
                valid=torch.stack(mask),
                ids=ids,
                queries=[r["id"] for r in examples],
            ),
            RUN / (split_name + "-slates.pt"),
        )
        print(split_name, "offered", sum(bool(v.sum()) for v in gains), "of", len(examples), flush=True)


if __name__ == "__main__":
    if sys.argv[1:] == ["graph"]:
        graph_input()
    else:
        native()
