"""Master citation snapshot and the agent's growing context graph H_k."""

from __future__ import annotations

from dataclasses import dataclass, field

import networkx as nx
import numpy as np
import pandas as pd
from torch_geometric.data import Data


@dataclass
class MasterGraph:
    """Frozen literature graph the agent expands from (never mutated)."""

    years: np.ndarray
    fields: np.ndarray
    titles: np.ndarray
    ids: np.ndarray
    neighbors: list[list[int]]  # undirected citation neighbors per node
    edge_index: np.ndarray  # [2, E] directed citing -> cited
    num_nodes: int

    def short_title(self, idx: int, max_len: int = 36) -> str:
        t = str(self.titles[idx] or self.ids[idx])
        return t if len(t) <= max_len else t[: max_len - 1] + "…"


def snapshot_master(data: Data, papers: pd.DataFrame, year_cutoff: int | None = None) -> MasterGraph:
    """Keep papers/edges with year / edge_year <= cutoff (None = keep all)."""
    n = int(data.num_nodes)
    years = data.year.cpu().numpy().astype(int)
    if year_cutoff is None:
        keep = np.ones(n, dtype=bool)
    else:
        keep = years <= year_cutoff

    keep_idx = np.where(keep)[0]
    old_to_new = {int(o): i for i, o in enumerate(keep_idx)}

    src, dst = data.edge_index.cpu().numpy()
    edge_year = data.edge_year.cpu().numpy().astype(int)
    mask = keep[src] & keep[dst]
    if year_cutoff is not None:
        mask &= edge_year <= year_cutoff
    src, dst = src[mask], dst[mask]
    new_src = np.array([old_to_new[int(s)] for s in src], dtype=np.int64)
    new_dst = np.array([old_to_new[int(d)] for d in dst], dtype=np.int64)
    edge_index = np.stack([new_src, new_dst], axis=0)

    nn = len(keep_idx)
    neighbors: list[list[int]] = [[] for _ in range(nn)]
    for s, d in zip(new_src.tolist(), new_dst.tolist()):
        neighbors[s].append(d)
        neighbors[d].append(s)
    neighbors = [sorted(set(nbrs)) for nbrs in neighbors]

    papers_kept = papers.iloc[keep_idx].reset_index(drop=True)
    fields = papers_kept["primary_field"].fillna("").astype(str).to_numpy()
    titles = papers_kept["title"].fillna("").astype(str).to_numpy()
    ids = papers_kept["openalex_id"].astype(str).to_numpy()
    return MasterGraph(
        years=years[keep_idx],
        fields=fields,
        titles=titles,
        ids=ids,
        neighbors=neighbors,
        edge_index=edge_index,
        num_nodes=nn,
    )


@dataclass
class ContextGraph:
    """Lagging deep-dive graph H_k built online by the agent."""

    master: MasterGraph
    graph: nx.DiGraph = field(default_factory=nx.DiGraph)
    read: set[int] = field(default_factory=set)
    frontier: set[int] = field(default_factory=set)
    last_pick: int | None = None

    def _add_node(self, idx: int, state: str) -> None:
        m = self.master
        if self.graph.has_node(idx):
            self.graph.nodes[idx]["state"] = state
            return
        self.graph.add_node(
            idx,
            state=state,
            title=m.short_title(idx),
            full_title=str(m.titles[idx]),
            field=str(m.fields[idx]),
            year=int(m.years[idx]),
            openalex_id=str(m.ids[idx]),
        )

    def _sync_edges(self) -> None:
        present = set(self.graph.nodes)
        for s, d in self.master.edge_index.T.tolist():
            if s in present and d in present and not self.graph.has_edge(s, d):
                self.graph.add_edge(s, d)

    def init_from_seeds(self, seeds: list[int]) -> None:
        if not seeds:
            raise ValueError("need at least one seed paper")
        for s in seeds:
            if not (0 <= s < self.master.num_nodes):
                raise ValueError(f"seed {s} outside master [0, {self.master.num_nodes})")
            self._add_node(s, "frontier")
            self.frontier.add(s)
        self._sync_edges()

    def read_and_expand(self, idx: int) -> dict:
        """Mark idx read, pull citation neighbors into the frontier, sync edges."""
        if idx not in self.frontier and idx not in self.read:
            raise ValueError(f"node {idx} is neither frontier nor read")
        self.frontier.discard(idx)
        self.read.add(idx)
        self._add_node(idx, "read")
        self.last_pick = idx

        new_frontier: list[int] = []
        for nbr in self.master.neighbors[idx]:
            if nbr in self.read:
                continue
            if nbr not in self.frontier:
                new_frontier.append(nbr)
            self.frontier.add(nbr)
            self._add_node(nbr, "frontier")

        self._sync_edges()
        # Nodes that somehow became both should stay read.
        for r in self.read:
            self.graph.nodes[r]["state"] = "read"
            self.frontier.discard(r)

        return {
            "chosen": idx,
            "chosen_id": str(self.master.ids[idx]),
            "chosen_title": str(self.master.titles[idx]),
            "chosen_field": str(self.master.fields[idx]),
            "new_frontier": new_frontier,
            "n_read": len(self.read),
            "n_frontier": len(self.frontier),
            "n_nodes": self.graph.number_of_nodes(),
            "n_edges": self.graph.number_of_edges(),
        }
