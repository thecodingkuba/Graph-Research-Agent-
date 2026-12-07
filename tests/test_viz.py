"""Tests for the figure-safe graph view (src/data/viz.py)."""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd
import torch
from torch_geometric.data import Data

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data import viz  # noqa: E402

#  0 article  "Graph Nets"             2019 ml       <- kept version
#  1 preprint "Graph nets."            2018 ml       <- duplicate of 0 (preprint, 1 year apart)
#  2 article  "GenBank"                2016 compbio  \  same generic title, both articles,
#  3 article  "GenBank"                2019 compbio  /  different abstracts -> NOT merged
#  4 article  "Correction to: X"       2020 ml       <- notice, dropped
#  5 article  "DEEP LEARNING FOR CELLS" 2020 compbio <- ALL-CAPS label fixed
#  6 article  "Lonely paper"           2021 ml       <- isolated, outside the largest component
TITLES = ["Graph Nets", "Graph nets.", "GenBank", "GenBank", "Correction to: X", "DEEP LEARNING FOR CELLS",
          "Lonely paper"]


def toy_view():
    papers = pd.DataFrame({
        "node_idx": range(7), "openalex_id": [f"W{i}" for i in range(7)], "title": TITLES,
        "abstract": ["a", "b", "db 2016", "db 2019", "", "c", "d"],
        "type": ["article", "preprint", "article", "article", "article", "article", "article"],
        "year": [2019, 2018, 2016, 2019, 2020, 2020, 2021],
        "selection_group": ["ml", "ml", "compbio", "compbio", "ml", "compbio", "ml"],
        "primary_field": "f", "primary_subfield": "s", "primary_topic": "t"})
    # 5 -> 1 (should become 5 -> 0), 5 -> 0 (duplicate after merge), 1 -> 0 (self-loop after merge),
    # 3 -> 2, 0 -> 2 (cross), 4 -> 0 (from the notice)
    ei = torch.tensor([[5, 5, 1, 3, 0, 4], [1, 0, 0, 2, 2, 0]])
    data = Data(edge_index=ei, year=torch.tensor(papers.year.values), num_nodes=7)
    return data, papers


def test_duplicate_versions_only_merges_real_versions():
    _, papers = toy_view()
    assert viz.duplicate_versions(papers) == {1: 0}


def test_clean_view():
    data, papers = toy_view()
    nodes, edges, rep = viz.clean_view(data, papers)
    assert nodes.openalex_id.tolist() == ["W0", "W2", "W3", "W5"]
    assert rep["merged_duplicate_versions"] == 1 and rep["dropped_notices"] == 1
    assert rep["dropped_outside_largest_component"] == 1  # the lonely paper
    by = dict(zip(nodes.openalex_id, nodes.id))
    got = set(zip(edges.source, edges.target))
    assert got == {(by["W5"], by["W0"]), (by["W3"], by["W2"]), (by["W0"], by["W2"])}
    assert edges.cross.tolist().count(True) == 2  # 5 -> 0 and 0 -> 2
    assert nodes.set_index("openalex_id").merged_from["W0"] == "W1"
    assert nodes.set_index("openalex_id").label["W5"] == "Deep Learning for Cells"
    assert nodes.set_index("openalex_id").in_degree["W2"] == 2


def test_display_title_truncates_on_word_boundary():
    t = viz.display_title("An extremely long title about graph neural networks for citations", max_len=30)
    assert len(t) <= 30 and t.endswith("…") and not t[:-1].endswith(" ")


def test_top_subgraph_and_graphml(tmp_path):
    data, papers = toy_view()
    nodes, edges, _ = viz.clean_view(data, papers)
    sub_n, sub_e = viz.top_subgraph(nodes, edges, n=2)
    assert len(sub_n) == 2 and sub_n.id.tolist() == [0, 1]
    assert set(sub_e.source) | set(sub_e.target) <= {0, 1}
    path = viz.export_graphml(nodes, edges, tmp_path / "g.graphml")
    root = ET.parse(path).getroot()
    ns = {"g": "http://graphml.graphdrawing.org/xmlns"}
    assert len(root.findall(".//g:node", ns)) == len(nodes) and len(root.findall(".//g:edge", ns)) == len(edges)
