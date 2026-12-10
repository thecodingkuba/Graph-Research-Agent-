"""A common, globally indexed candidate pool for all reading policies."""

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import json
import os
from .lexical import LiteratureIndex

import numpy as np
import torch
from torch.nn import functional as F
from torch_geometric.utils import to_undirected

from src.data.embeddings import SciBertEncoder
from src.data.graph import load_dataset
from src.models.gnn import LinkModel
from src.eval.baselines import _pagerank_iter

ROUTES = ("question", "gap", "citation", "embedding")
CONTROLLERS = ("text-fixed", "text", "gnn-fixed", "gnn", "walk", "citation")
RANKERS = (
    "random",
    "degree",
    "cosine",
    "pagerank",
    "ppr",
    "common",
    "adamic",
    "mlp-decoder",
    "mlp-neighbors",
    "sage-decoder",
    "sage-neighbors",
    "gat-decoder",
    "gat-neighbors",
    "deepwalk",
)


@dataclass
class Shortlist:
    nodes: list[int]
    ranks: dict[str, dict[int, int]]
    scores: dict[int, float]


class Corpus:
    def __init__(self, directory: Path, *, checkpoint=None, walk_file=None, cutoff=None, encoder=None):
        self.data, self.papers = load_dataset(directory)
        self.ids = self.papers.openalex_id.astype(str).tolist()
        self.titles = self.papers.title.fillna("").astype(str).tolist()
        self.abstracts = self.papers.abstract.fillna("").astype(str).tolist()
        self.title_cache = {}
        self.encoder = encoder or SciBertEncoder(device="cpu")
        self.x = F.normalize(self.data.x.float())
        self.cutoff = cutoff if cutoff is not None else int(self.data.year.max())
        self.visible = self.data.year <= self.cutoff
        self.eligible = {i for i, a in enumerate(self.abstracts) if a.strip() and self.visible[i]}
        self.protocol = os.environ.get("RESEARCH_RETRIEVAL", "dense-v1")
        if self.protocol not in (
            "dense-v1",
            "hybrid-v2",
            "screened-v3",
            "focused-v4",
            "concept-v5",
            "topic-v6",
            "grounded-v7",
        ):
            raise ValueError("Unknown research retrieval protocol")
        self.lexical = (
            LiteratureIndex(directory, self.cutoff, self.titles, self.abstracts, self.eligible)
            if self.protocol != "dense-v1"
            else None
        )
        e = self.data.edge_index
        self.edges = e[:, self.visible[e[0]] & self.visible[e[1]]]
        self.degree = torch.bincount(self.edges[1], minlength=len(self.ids)).float()
        self.undirected = to_undirected(self.edges, num_nodes=len(self.ids))
        self.neighbors = [[] for _ in self.ids]
        for u, v in self.undirected.T.tolist():
            self.neighbors[u].append(v)
        self.graph = self.z = self.model = self.walk = None
        if checkpoint:
            self._load_model(Path(checkpoint))
        if walk_file:
            bundle = torch.load(walk_file, weights_only=True, map_location="cpu")
            if bundle["ids"] != self.ids or bundle["cutoff"] != self.cutoff:
                raise ValueError("DeepWalk index and corpus snapshot differ")
            self.walk = F.normalize(bundle["vectors"])

    @torch.inference_mode()
    def _load_model(self, path, *, inductive=False):
        cfg = json.loads((path / "config.json").read_text())
        if not inductive and cfg["split_meta"]["num_nodes"] != len(self.ids):
            raise ValueError("Use a checkpoint trained on this corpus build")
        if self.cutoff < max(cfg["split_meta"]["years"]["train"]):
            raise ValueError("The checkpoint used training papers after this cutoff")
        self.model = LinkModel(
            torch.zeros(self.x.shape[1]),
            torch.ones(self.x.shape[1]),
            cfg["encoder"],
            cfg["decoder"],
            cfg["hidden"],
            cfg["layers"],
            cfg["heads"],
            cfg["dropout"],
            not cfg["no_age"],
            cfg["degree"],
            cfg.get("aggr", "mean"),
        ).eval()
        self.model.load_state_dict(torch.load(path / "model.pt", map_location="cpu", weights_only=True))
        self.kind = cfg["encoder"]
        edges = {"undirected": self.undirected, "directed": self.edges, "reverse": self.edges.flip(0)}[
            cfg["direction"]
        ]
        if self.kind == "sage":
            n = len(self.ids)
            edges = (
                torch.sparse_coo_tensor(edges.flip(0), torch.ones(edges.shape[1]), (n, n))
                .coalesce()
                .to_sparse_csr()
            )
        self.z = self.model.encode(self.data.x.float(), self.data.year, edges, self.cutoff + 1, self.degree)
        self.graph = F.normalize(
            self.model.decoder.dst(self.z) if hasattr(self.model.decoder, "dst") else self.z
        )

    @lru_cache(maxsize=256)
    def encode(self, text):
        return F.normalize(torch.as_tensor(self.encoder.encode([text])))[0]

    @lru_cache(maxsize=256)
    def text_order(self, text, phrases=()):
        dense = self.ordered(self.x @ self.encode(text), self.eligible, 300)
        if self.lexical is None:
            return tuple(dense)
        scores = {node: 1 / (60 + rank) for rank, node in enumerate(dense, 1)}
        for rank, node in enumerate(self.lexical.search(text), 1):
            scores[node] = scores.get(node, 0) + 2 / (60 + rank)
        for phrase in phrases:
            for rank, node in enumerate(self.lexical.search(phrase, 100), 1):
                scores[node] = scores.get(node, 0) + 1 / (60 + rank)
        if self.protocol in ("focused-v4", "concept-v5", "topic-v6", "grounded-v7"):
            for rank, node in enumerate(self.lexical.concepts(text, phrases), 1):
                scores[node] = scores.get(node, 0) + 4 / (30 + rank)
        return tuple(sorted(scores, key=lambda i: (-scores[i], self.ids[i])))

    def anchors_for(self, query, phrases=(), groups=()):
        ordinary = self.text_order(query, phrases)
        if groups:
            both = self.lexical.intersection(groups)
            return list(dict.fromkeys((*both, *ordinary)))[:5]
        return list(ordinary[:5])

    def ordered(self, scores, allowed, limit):
        pool = np.fromiter(allowed, dtype=int)
        if not pool.size:
            return []
        values = scores.detach().cpu().numpy()[pool]
        order = np.lexsort((self.id_keys[pool], -values))
        return pool[order[:limit]].tolist()

    @property
    @lru_cache(maxsize=1)
    def id_keys(self):
        return np.array(self.ids)

    @lru_cache(maxsize=1)
    def adjacency(self, directed):
        e = self.edges if directed else self.undirected
        n = len(self.ids)
        return (
            torch.sparse_coo_tensor(e.flip(0), torch.ones(e.shape[1]), (n, n)).coalesce(),
            torch.bincount(e[0], minlength=n).float(),
        )

    def _single(self, method, text, anchors, rng):
        cos = self.x @ self.encode(text)
        if method == "cosine":
            return cos
        if method == "degree":
            return self.degree
        if method == "random":
            return torch.from_numpy(rng.random(len(self.ids)))
        if method in ("common", "adamic", "pagerank", "ppr"):
            seeds = self.ordered(cos, self.visible.nonzero().flatten().tolist(), 100)
            adj, degree = self.adjacency(method == "pagerank")
            restart = torch.zeros(len(self.ids), 1)
            restart[seeds] = 1
            if method == "adamic":
                restart /= torch.log1p(degree[:, None]).clamp_min(1e-6)
            if method in ("common", "adamic"):
                return torch.sparse.mm(adj, restart).flatten()
            if method == "pagerank":
                restart = self.visible.float()[:, None]
            return _pagerank_iter(
                adj, degree, restart / restart.sum(), 0.85, 50 if method == "pagerank" else 30
            ).flatten()
        if method == "deepwalk":
            if self.walk is None:
                raise ValueError("DeepWalk requires a fitted walk index")
            return self._similarity(self.walk, anchors)
        if self.model is None or not method.startswith(self.kind + "-"):
            raise ValueError(f"{method} requires a matching encoder checkpoint")
        if method.endswith("-neighbors"):
            return self._similarity(self.graph, anchors)
        # Bound peak decoder memory independently of the number of anchors.
        pool = torch.arange(len(self.ids))
        scores = torch.full((len(pool),), -torch.inf)
        for u in anchors:
            scores = torch.maximum(scores, self.model.decoder.score(self.z[u : u + 1], self.z, pool)[0])
        return scores

    @staticmethod
    def _similarity(vectors, anchors):
        valid = vectors[anchors].norm(dim=1) > 0
        if not valid.any():
            return torch.full((len(vectors),), -torch.inf)
        scores = (vectors @ vectors[anchors][valid].T).amax(1)
        return scores.masked_fill(vectors.norm(dim=1) == 0, -torch.inf)

    @torch.inference_mode()
    def shortlist(self, query, gap, anchors, read, method, rng, phrases=(), groups=()):
        allowed = self.eligible.difference(read)
        if not allowed:
            return Shortlist([], {}, {})
        if method in RANKERS:
            allowed.difference_update(anchors)
            values = self._single(method, gap or query, anchors, rng)
            nodes = [i for i in self.ordered(values, allowed, 50) if torch.isfinite(values[i])]
            return Shortlist(nodes, {}, {i: float(values[i]) for i in nodes})
        if self.lexical is None:
            routes = {"question": self.ordered(self.x @ self.encode(query), allowed, 50)}
            if gap and gap != query and not method.endswith("-fixed"):
                routes["gap"] = self.ordered(self.x @ self.encode(gap), allowed, 50)
        else:
            original = self.text_order(query, phrases)
            if groups:
                joint = tuple(i for i in self.lexical.intersection(groups) if i in allowed)
                if joint:
                    # Exhaust papers mentioning both concepts before widening to one-concept bridges.
                    original = joint
            # Citation and gap routes can promote papers beyond the first 50 while staying
            # within the original question's lexical or semantic neighborhood.
            allowed.intersection_update(original[:250])
            routes = {"question": [i for i in original if i in allowed][:50]}
            if gap and gap != query and not method.endswith("-fixed"):
                routes["gap"] = [i for i in self.text_order(gap) if i in allowed][:50]
        if method not in ("text", "text-fixed"):
            counts = {}
            for u in anchors:
                for v in self.neighbors[u]:
                    if v in allowed and v not in anchors:
                        counts[v] = counts.get(v, 0) + 1
            qscore = self.x @ self.encode(query)
            routes["citation"] = sorted(counts, key=lambda i: (-counts[i], -float(qscore[i]), self.ids[i]))[
                :50
            ]
            if method != "citation":
                vec = self.walk if method == "walk" else self.graph
                if vec is None:
                    raise ValueError(f"{method} requires its graph embedding index")
                sim = self._similarity(vec, anchors)
                routes["embedding"] = [
                    i for i in self.ordered(sim, allowed.difference(anchors), 50) if torch.isfinite(sim[i])
                ]
        ranks = {name: {i: r for r, i in enumerate(ids, 1)} for name, ids in routes.items()}
        scores = {}
        for route, ranking in ranks.items():
            for i, r in ranking.items():
                scores[i] = scores.get(i, 0.0) + (2 if self.lexical and route == "question" else 1) / (
                    60 + r
                )
        nodes = sorted(scores, key=lambda i: (-scores[i], self.ids[i]))[:50]
        return Shortlist(nodes, ranks, scores)

    def features(self, query, gap, shortlist, read, remaining):
        nodes = shortlist.nodes
        # Titles alone enter the actor. The reader sees the abstract only after selection.
        missing = [i for i in nodes if i not in self.title_cache]
        for batch in range(0, len(missing), 32):
            ids = missing[batch : batch + 32]
            vectors = F.normalize(torch.as_tensor(self.encoder.encode([self.titles[i] for i in ids])))
            self.title_cache.update(zip(ids, vectors))
        titles = torch.stack([self.title_cache[i] for i in nodes])
        ranks = torch.tensor(
            [
                [1 / (60 + shortlist.ranks[r][i]) if i in shortlist.ranks.get(r, {}) else 0 for r in ROUTES]
                for i in nodes
            ]
        )
        novelty = (titles @ self.x[sorted(read)].T).amax(1) if read else torch.zeros(len(nodes))
        return torch.cat(
            [
                titles,
                (titles @ self.encode(query))[:, None],
                (titles @ self.encode(gap or query))[:, None],
                ranks,
                novelty[:, None],
                torch.full((len(nodes), 1), remaining),
            ],
            1,
        )
