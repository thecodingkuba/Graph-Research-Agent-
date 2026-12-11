"""PPO selector whose embedding-rank feature is varied in matched ablations."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import torch
from torch import nn

from .policy import Selector

EMBEDDING_METHODS = ("scibert", "mlp", "sage", "gat", "deepwalk", "joint")
VECTOR_SPACES = ("scibert", "mlp", "sage", "gat", "deepwalk")


def load_embedding_vectors(corpus, directory: Path, method: str):
    if method not in EMBEDDING_METHODS:
        raise ValueError(f"Unknown embedding method: {method}")
    directory = Path(directory)
    manifest_path = directory / "manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(
            f"Missing {manifest_path}; run scripts/prepare_context_vectors.py first"
        )
    manifest_bytes = manifest_path.read_bytes()
    manifest = json.loads(manifest_bytes)
    ids_sha256 = hashlib.sha256("\n".join(corpus.ids).encode()).hexdigest()
    if manifest.get("paper_ids_sha256") != ids_sha256:
        raise ValueError("Embedding vectors do not match the current paper-ID order")
    needed = VECTOR_SPACES if method == "joint" else (method,)
    vectors = {}
    for name in needed:
        path = directory / f"{name}.pt"
        expected = manifest.get("spaces", {}).get(name, {}).get("file_sha256")
        if not expected or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Embedding vector fingerprint mismatch for {name}: {path}")
        table = torch.load(path, map_location="cpu", weights_only=True)
        if table.ndim != 2 or table.shape[0] != len(corpus.ids) or not torch.isfinite(table).all():
            raise ValueError(f"Invalid embedding table for {name}: {tuple(table.shape)}")
        vectors[name] = table.float()
    return vectors, hashlib.sha256(manifest_bytes).hexdigest()


class EmbeddingRankSelector(Selector):
    """PPO over the standard 776 features with one method-specific rank signal.

    Candidate generation and LLM screening stay fixed. The base GraphSAGE
    embedding-route feature is replaced with a reciprocal rank from the selected
    Part One embedding method, computed over the original retrieved candidate
    pool. Joint sums within-pool ranks from the five embedding spaces.
    """

    schema = "paper-embedding-rank-ppo-v1"

    def __init__(self, method: str, vectors: dict[str, torch.Tensor], manifest_sha256: str):
        if method not in EMBEDDING_METHODS:
            raise ValueError(f"Unknown embedding method: {method}")
        super().__init__()
        self.hidden = nn.Sequential(nn.Linear(776, 64), nn.Tanh())
        self.method = method
        # Keep frozen full-corpus tables outside Module state_dict/checkpoints.
        self.vectors = vectors
        self.manifest_sha256 = manifest_sha256

    @staticmethod
    def _scores(method, vectors, corpus, nodes, anchors, query, gap):
        table = vectors[method]
        candidates = table[nodes]
        if method == "scibert":
            query_vector = corpus.encode(gap or query)
            return (candidates @ query_vector).tolist()
        anchor_nodes = [a for a in dict.fromkeys(anchors) if a not in nodes and table[a].norm().item() > 0]
        if not anchor_nodes:
            return [0.0] * len(nodes)
        similarities = candidates @ table[anchor_nodes].T
        return similarities.amax(dim=1).tolist()

    def _rank_map(self, corpus, shortlist, anchors, query, gap):
        pool = list(shortlist.scores) or list(shortlist.nodes)
        pool = list(dict.fromkeys(pool))
        if not pool:
            return {}
        spaces = VECTOR_SPACES if self.method == "joint" else (self.method,)
        rank_sums = {node: 0 for node in pool}
        for space in spaces:
            scores = self._scores(space, self.vectors, corpus, pool, anchors, query, gap)
            ranked = sorted(
                zip(pool, scores, strict=True),
                key=lambda item: (-item[1], corpus.ids[item[0]]),
            )
            for rank, (node, _score) in enumerate(ranked, start=1):
                rank_sums[node] += rank
        return {
            node: rank
            for rank, node in enumerate(
                sorted(pool, key=lambda node: (rank_sums[node], corpus.ids[node])), start=1
            )
        }

    def candidate_features(self, corpus, query, gap, shortlist, read, remaining, *, anchors=()):
        features = corpus.features(query, gap, shortlist, read, remaining)
        if features.shape[1] != 776:
            raise ValueError(f"Expected the 776-feature PPO state, got {features.shape[1]}")
        ranks = self._rank_map(corpus, shortlist, anchors, query, gap)
        # In the 776-vector layout, -3 is the embedding-route reciprocal rank.
        features[:, -3] = torch.tensor(
            [1 / (60 + ranks[node]) if node in ranks else 0.0 for node in shortlist.nodes],
            dtype=features.dtype,
        )
        return features


def selector_from_bundle(bundle, corpus, vector_directory: Path):
    if bundle.get("schema") != EmbeddingRankSelector.schema:
        raise ValueError("Incompatible embedding-rank PPO checkpoint")
    method = bundle.get("advice_embedding")
    vectors, manifest_sha = load_embedding_vectors(corpus, vector_directory, method)
    if bundle.get("embedding_manifest_sha256") != manifest_sha:
        raise ValueError("PPO checkpoint and embedding vector manifest do not match")
    selector = EmbeddingRankSelector(method, vectors, manifest_sha).eval()
    selector.load_state_dict(bundle["model"])
    return selector
