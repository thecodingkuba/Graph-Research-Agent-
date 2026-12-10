"""Project the frozen native encoders onto the transfer graph without relevance labels."""

import hashlib
import os

import torch
from torch.nn import functional as F

from cache_confirmatory_slates import FixedEncoder, OUT, ROOT, RUN, dump
from src.research.retrieval import Corpus


def main():
    torch.set_num_threads(2)
    os.environ["RESEARCH_RETRIEVAL"] = "grounded-v7"
    corpus = Corpus(RUN / "litsearch", encoder=FixedEncoder([], []), cutoff=2024)
    walk = torch.load(RUN / "litsearch-walk.pt", weights_only=True)
    assert walk["ids"] == corpus.ids and walk["cutoff"] == corpus.cutoff
    vectors = F.normalize(walk["vectors"])
    paths = corpus.edges[
        :, torch.randperm(corpus.edges.shape[1], generator=torch.Generator().manual_seed(224))[:16000]
    ]
    a, b = paths
    random = torch.randperm(len(b), generator=torch.Generator().manual_seed(934))
    related = float((vectors[a] * vectors[b]).sum(1).mean())
    permuted = float((vectors[a] * vectors[b[random]]).sum(1).mean())
    if not torch.isfinite(vectors).all() or related <= permuted:
        raise ValueError("Walk representation failed edge sanity check")
    audit = dict(
        walks=walk["walks"],
        length=walk["length"],
        seed=walk["seed"],
        n_edges=len(a),
        edge_cosine=related,
        permuted_edge_cosine=permuted,
        nonzero=int((vectors.norm(dim=1) > 0).sum()),
        log="Gensim printed two ignored BLAS callback exceptions; all vectors passed the finite-value and edge-similarity checks.",
    )
    torch.save(vectors, RUN / "litsearch/walk-vectors.pt")
    for label, directory in [("mlp", "mlp_deg_s0"), ("gat", "overnight_20261209_gat50k")]:
        ckpt = ROOT / "runs" / directory
        corpus._load_model(ckpt, inductive=True)
        assert torch.isfinite(corpus.graph).all()
        torch.save(corpus.graph, RUN / f"litsearch/{label}-vectors.pt")
        audit[label + "_checkpoint_sha256"] = hashlib.sha256((ckpt / "model.pt").read_bytes()).hexdigest()
    dump(OUT / "surface-audit.json", audit)


if __name__ == "__main__":
    main()
