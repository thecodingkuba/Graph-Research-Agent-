"""A cleaned *view* of the citation graph for figures and graph-drawing tools.

The training graph (graph.pt / papers.parquet) is never modified: models and splits depend on its
node order. This module derives a separate node and edge table that is safe to draw:

  - merges duplicate versions of the same paper (e.g. a preprint and its journal version). Same
    normalized title AND (same non-empty abstract OR one of them is a preprint) AND years at most 3
    apart. Generic titles that are really different works (the annual "GenBank" database papers,
    two surveys both called "Deep learning") are therefore NOT merged. Edges are re-pointed to the
    kept version (the article, else the earliest), and self-loops and duplicates are dropped.
  - drops notice-like records (corrections, errata, retractions, editorials, addenda, comments)
  - optionally keeps only the largest connected component (96% of the 50k build), and only
    some years, groups or languages
  - gives every node a readable display label (no ALL-CAPS, single spaces, truncated)

    from src.data.viz import clean_view, export_graphml
    nodes, edges, report = clean_view(data, papers, years=range(2019, 2025))
    export_graphml(nodes, edges, "figures/graph.graphml")       # Gephi, Cytoscape, yEd, networkx
"""

from __future__ import annotations

import re
from pathlib import Path
from xml.sax.saxutils import escape

import numpy as np
import pandas as pd
import torch
from torch_geometric.data import Data

NOTICE = re.compile(r"^\s*(correction|erratum|corrigendum|retraction|retracted|editorial|expression of concern|"
                    r"withdrawn|addendum|reply to|response to|comment on|author correction|publisher correction)\b",
                    re.IGNORECASE)
SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "from", "in", "into", "of", "on", "or", "the", "to",
         "via", "vs", "with"}


def normalize_title(t: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(t).lower()).strip()


def display_title(t: str, max_len: int = 60) -> str:
    """Readable label: collapse whitespace, fix ALL-CAPS titles, truncate on a word boundary."""
    t = re.sub(r"\s+", " ", str(t)).strip()
    letters = [c for c in t if c.isalpha()]
    if letters and sum(c.isupper() for c in letters) / len(letters) > 0.8:
        words = t.lower().split(" ")
        t = " ".join(w if (i and w in SMALL) else w[:1].upper() + w[1:] for i, w in enumerate(words))
    if len(t) > max_len:
        cut = t[: max_len - 1].rsplit(" ", 1)[0].rstrip(" ,;:-")
        t = cut + "…"
    return t


def duplicate_versions(papers: pd.DataFrame, max_year_gap: int = 3) -> dict[int, int]:
    """{node_idx: kept node_idx} for papers that are another version of a kept paper."""
    p = papers.assign(_norm=papers.title.map(normalize_title),
                      _abs=papers.abstract.fillna("").str.strip().str.lower().str[:300])
    mapping: dict[int, int] = {}
    for _, g in p[p._norm.duplicated(keep=False) & (p._norm.str.len() > 0)].groupby("_norm"):
        g = g.assign(_rank=(g.type != "article").astype(int)).sort_values(["_rank", "year", "node_idx"])
        keep = g.iloc[0]
        for _, row in g.iloc[1:].iterrows():
            same_abs = len(keep._abs) > 0 and keep._abs == row._abs
            preprint = "preprint" in (keep.type, row.type)
            if (same_abs or preprint) and abs(int(row.year) - int(keep.year)) <= max_year_gap:
                mapping[int(row.node_idx)] = int(keep.node_idx)
    return mapping


def _largest_component(n: int, src: np.ndarray, dst: np.ndarray) -> np.ndarray:
    """Boolean mask of the largest weakly connected component (min-label propagation)."""
    und = torch.from_numpy(np.stack([np.concatenate([src, dst]), np.concatenate([dst, src])]))
    lab = torch.arange(n)
    while True:
        new = lab.scatter_reduce(0, und[1], lab[und[0]], reduce="amin")
        if torch.equal(new, lab):
            break
        lab = new
    # isolated nodes are their own component; pick the biggest label among nodes with edges
    sizes = torch.bincount(lab, minlength=n)
    return (lab == sizes.argmax()).numpy()


def clean_view(data: Data, papers: pd.DataFrame, years=None, groups=None, merge_duplicates: bool = True,
               drop_notices: bool = True, largest_component: bool = True, languages=None,
               label_len: int = 60) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    """Node table, edge table (source/target are `id`s of the node table) and a cleaning report."""
    report: dict = {"papers_in": len(papers), "edges_in": int(data.edge_index.size(1))}
    src, dst = data.edge_index[0].numpy(), data.edge_index[1].numpy()
    keep = np.ones(len(papers), dtype=bool)

    remap = np.arange(len(papers))
    if merge_duplicates:
        dup = duplicate_versions(papers)
        for a, b in dup.items():
            remap[a] = b
            keep[a] = False
        report["merged_duplicate_versions"] = len(dup)
    src, dst = remap[src], remap[dst]
    if drop_notices:
        notice = papers.title.str.match(NOTICE).to_numpy()
        report["dropped_notices"] = int((notice & keep).sum())
        keep &= ~notice
    if years is not None:
        keep &= papers.year.isin(list(years)).to_numpy()
    if groups is not None:
        keep &= papers.selection_group.isin(list(groups)).to_numpy()
    if languages is not None:  # e.g. ("en",): 99.7% of the 50k build
        lang = papers.language.isin(list(languages)).to_numpy()
        report["dropped_other_languages"] = int((keep & ~lang).sum())
        keep &= lang

    e = keep[src] & keep[dst] & (src != dst)
    src, dst = src[e], dst[e]
    pairs = np.unique(np.stack([src, dst], 1), axis=0) if len(src) else np.zeros((0, 2), dtype=np.int64)
    src, dst = pairs[:, 0], pairs[:, 1]
    if largest_component and len(src):
        lcc = _largest_component(len(papers), src, dst)
        report["dropped_outside_largest_component"] = int((keep & ~lcc).sum())
        keep &= lcc
        e = keep[src] & keep[dst]
        src, dst = src[e], dst[e]

    idx = np.nonzero(keep)[0]
    new_id = -np.ones(len(papers), dtype=np.int64)
    new_id[idx] = np.arange(len(idx))
    P = papers.iloc[idx]
    indeg = np.bincount(new_id[dst], minlength=len(idx))
    outdeg = np.bincount(new_id[src], minlength=len(idx))
    merged_from: dict[int, list[str]] = {}
    if merge_duplicates:
        for a, b in duplicate_versions(papers).items():
            merged_from.setdefault(b, []).append(str(papers.openalex_id.iloc[a]))
    nodes = pd.DataFrame({
        "id": np.arange(len(idx)), "node_idx": idx, "openalex_id": P.openalex_id.to_numpy(),
        "label": P.title.map(lambda t: display_title(t, label_len)).to_numpy(), "title": P.title.to_numpy(),
        "year": P.year.to_numpy(), "group": P.selection_group.to_numpy(),
        "field": P.primary_field.to_numpy(), "subfield": P.primary_subfield.to_numpy(),
        "topic": P.primary_topic.to_numpy(), "in_degree": indeg, "out_degree": outdeg,
        "merged_from": [";".join(merged_from.get(int(i), [])) for i in idx]})
    g = papers.selection_group.to_numpy()
    edges = pd.DataFrame({"source": new_id[src], "target": new_id[dst],
                          "year": data.year.numpy()[src], "cross": g[src] != g[dst]})
    report.update({"papers_out": len(nodes), "edges_out": len(edges),
                   "cross_edge_share": float(edges.cross.mean()) if len(edges) else 0.0})
    return nodes, edges, report


def top_subgraph(nodes: pd.DataFrame, edges: pd.DataFrame, n: int = 300, per_group: bool = True,
                 largest_component: bool = True):
    """The n most-cited nodes (inside the view), split evenly between groups, and their edges.

    With largest_component, papers that are disconnected from the rest of the selection are dropped,
    so slightly fewer than n can remain.
    """
    if per_group:
        pick = nodes.groupby("group", group_keys=False).apply(
            lambda g: g.nlargest(n // nodes.group.nunique(), "in_degree"))
    else:
        pick = nodes.nlargest(n, "in_degree")
    ids = set(pick.id)
    e = edges[edges.source.isin(ids) & edges.target.isin(ids)]
    if largest_component and len(e):
        lcc = _largest_component(len(nodes), e.source.to_numpy(), e.target.to_numpy())
        ids = {i for i in ids if lcc[i]}
        e = e[e.source.isin(ids) & e.target.isin(ids)]
    remap = {old: new for new, old in enumerate(sorted(ids))}
    sub = nodes[nodes.id.isin(ids)].sort_values("id").assign(id=lambda d: d.id.map(remap))
    return sub.reset_index(drop=True), e.assign(source=e.source.map(remap), target=e.target.map(remap))


def export_graphml(nodes: pd.DataFrame, edges: pd.DataFrame, path) -> Path:
    """Write a GraphML file (directed, citing -> cited) with node and edge attributes."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    ncols = [c for c in nodes.columns if c != "id"]
    ecols = [c for c in edges.columns if c not in ("source", "target")]

    def kind(s):
        t = pd.api.types
        return "boolean" if t.is_bool_dtype(s) else "int" if t.is_integer_dtype(s) else \
            "double" if t.is_float_dtype(s) else "string"

    def val(v):
        return str(v).lower() if isinstance(v, (bool, np.bool_)) else escape(str(v))
    with path.open("w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<graphml xmlns="http://graphml.graphdrawing.org/xmlns">\n')
        for c in ncols:
            f.write(f'  <key id="n_{c}" for="node" attr.name="{c}" attr.type="{kind(nodes[c])}"/>\n')
        for c in ecols:
            f.write(f'  <key id="e_{c}" for="edge" attr.name="{c}" attr.type="{kind(edges[c])}"/>\n')
        f.write('  <graph edgedefault="directed">\n')
        for row in nodes.itertuples(index=False):
            d = row._asdict()
            f.write(f'    <node id="n{d["id"]}">' + "".join(f'<data key="n_{c}">{val(d[c])}</data>' for c in ncols)
                    + "</node>\n")
        for i, row in enumerate(edges.itertuples(index=False)):
            d = row._asdict()
            f.write(f'    <edge id="e{i}" source="n{d["source"]}" target="n{d["target"]}">'
                    + "".join(f'<data key="e_{c}">{val(d[c])}</data>' for c in ecols) + "</edge>\n")
        f.write("  </graph>\n</graphml>\n")
    return path
