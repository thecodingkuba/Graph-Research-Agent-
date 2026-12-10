"""Blind external predictions; gold labels never enter a retriever, encoder or selector."""

import gzip
import json
import os
import sys

import numpy as np
import torch
from torch.nn import functional as F
from cache_confirmatory_slates import FixedEncoder, MINILM, OUT, ROOT, RUN, read
from src.research.retrieval import Corpus
from src.research.search_selector import SearchCorpus, SearchEncoder, from_bundle


def save(name, preds):
    with gzip.open(RUN / f"{name}-predictions.json.gz", "wt") as f:
        json.dump(preds, f)


def main():
    torch.set_num_threads(2)
    os.environ["RESEARCH_RETRIEVAL"] = "grounded-v7"
    qs = [(r["id"], r["query"]) for r in read(OUT / "external-queries.json")]
    encoder = FixedEncoder(
        read(RUN / "encode-queries.json"), np.load(RUN / "queries-vectors.npy").astype("float32")
    )
    base = Corpus(RUN / "litsearch", encoder=encoder, cutoff=2024)
    if sys.argv[1:] == ["surfaces"]:
        return surfaces(base, qs)
    base._load_model(ROOT / "runs/sage_deg_knn100_s0", inductive=True)
    torch.save(base.graph, RUN / "litsearch/sage-vectors.pt")
    db = base.lexical.db.execute("pragma database_list").fetchone()[2]
    (RUN / "bm25-path.txt").write_text(db)
    models = {
        f"{p}-s{s}": from_bundle(torch.load(OUT / f"checkpoints/{p}-s{s}.pt", weights_only=True))
        for p in ("supervised", "ppo")
        for s in range(3)
    }
    paired = SearchEncoder(MINILM, "mps")
    result = {}
    feature_cache = {}
    for i, (uid, q) in enumerate(qs):
        rng = np.random.default_rng(224 + i)
        seeds = base.anchors_for(q)
        slate = base.shortlist(q, q, seeds, set(), "gnn", rng)
        original = [base.ids[n] for n in slate.nodes]
        r = {"fused-sage": original}
        if original:
            x = SearchCorpus(base, paired).features(q, q, slate, set(), 1.0)
            if "--cache-features" in sys.argv:
                feature_cache[uid] = (x.cpu(), original)
            with torch.inference_mode():
                for name, model in models.items():
                    order = model.scores(x)[0].argsort(descending=True, stable=True).tolist()
                    r[name] = [original[n] for n in order]
                order = x[:, 0].argsort(descending=True, stable=True).tolist()
                r["pretrained-title"] = [original[n] for n in order]
        else:
            r.update({name: [] for name in [*models, "pretrained-title"]})
        result[uid] = r
        if i % 100 == 0:
            print("wide", i, flush=True)
    if "--cache-features" in sys.argv:
        with gzip.open(RUN / "wide-predictions.json.gz", "rt") as fp:
            assert json.load(fp) == result, "Original three-seed predictions changed"
        torch.save(feature_cache, RUN / "external-study-features.pt")
    else:
        save("wide", result)


def surfaces(base, qs):
    from scipy.sparse import csr_matrix

    n = len(base.ids)

    def sparse(edges):
        a, b = edges.numpy()
        a = csr_matrix((np.ones(len(a), dtype="float32"), (b, a)), shape=(n, n))
        return a, np.asarray(a.sum(0)).flatten()

    def pr(adj, degree, restart, iters):
        p = restart / restart.sum()
        r = p.copy()
        denom = np.maximum(degree, 1)
        for _ in range(iters):
            p = 0.15 * r + 0.85 * (adj @ (p / denom) + p[degree == 0].sum() * r)
        return torch.from_numpy(p)

    und, degree = sparse(base.undirected)
    directed, dout = sparse(base.edges)
    global_rank = pr(directed, dout, base.visible.float().numpy(), 50)
    walk = torch.load(RUN / "litsearch-walk.pt", weights_only=True)
    assert (
        walk["ids"] == base.ids and walk["cutoff"] == base.cutoff and torch.isfinite(walk["vectors"]).all()
    )
    base.walk = F.normalize(walk["vectors"])
    results = {}
    for i, (uid, q) in enumerate(qs):
        rng = np.random.default_rng(224 + i)
        seed = base.anchors_for(q)
        # Search baselines operate across all readable papers. Pure graph expansion below excludes its seeds.
        cos = base.x @ base.encode(q)
        indices = base.ordered(cos, base.visible.nonzero().flatten().tolist(), 100)
        restart = np.zeros(n, dtype="float32")
        restart[indices] = 1
        r = {
            "bm25": list(base.lexical.search(q, 50)),
            "cosine": base.ordered(cos, base.eligible, 50),
            "text-fusion": list(base.text_order(q)[:50]),
            "degree": base.ordered(base.degree, base.eligible, 50),
            "random": base.ordered(torch.from_numpy(rng.random(n)), base.eligible, 50),
            "pagerank": base.ordered(global_rank, base.eligible, 50),
        }
        allowed = base.eligible.difference(seed)
        for name, values in [
            ("ppr", pr(und, degree, restart, 30)),
            ("common", torch.from_numpy(und @ restart)),
            ("adamic", torch.from_numpy(und @ (restart / np.maximum(np.log1p(degree), 1e-6)))),
        ]:
            r[name] = base.ordered(values, allowed, 50)
        for label, method in [
            ("citation-fusion", "citation"),
            ("walk-fusion", "walk"),
            ("deepwalk-neighbors", "deepwalk"),
        ]:
            r[label] = base.shortlist(q, q, seed, set(), method, rng).nodes
        results[uid] = {k: [base.ids[j] for j in v] for k, v in r.items()}
        if i % 100 == 0:
            print("text and topology", i, flush=True)
    save("surfaces", results)
    for arch, path in [
        ("sage", "sage_deg_knn100_s0"),
        ("mlp", "mlp_deg_s0"),
        ("gat", "overnight_20261209_gat50k"),
    ]:
        base._load_model(ROOT / "runs" / path, inductive=True)
        for i, (uid, q) in enumerate(qs):
            seed = base.anchors_for(q)
            rng = np.random.default_rng(224 + i)
            for lab, method in [
                (arch + "-neighbors", arch + "-neighbors"),
                (arch + "-decoder", arch + "-decoder"),
            ] + ([] if arch == "sage" else [("fused-" + arch, "gnn")]):
                results[uid][lab] = [
                    base.ids[j] for j in base.shortlist(q, q, seed, set(), method, rng).nodes
                ]
        save("surfaces", results)
        print("finished", arch, flush=True)


if __name__ == "__main__":
    main()
