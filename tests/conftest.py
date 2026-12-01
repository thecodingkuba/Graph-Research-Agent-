"""Shared fixtures. The toy citation graph:

    node  year  group     edges (citing -> cited)
    0     2018  A         0 -> 4   "newer" edge (OpenAlex reprint dating)
    1     2018  B
    2     2019  A         2 -> 0,  2 -> 5 (cites a 2020 paper)
    3     2019  B         3 -> 0 (cross)
    4     2020  A         4 -> 2,  4 -> 1 (cross),  4 -> 6 (same year)
    5     2020  B         5 -> 3
    6     2020  A
"""

import pandas as pd
import pytest
import torch
from torch_geometric.data import Data

EDGES = [(0, 4), (2, 0), (2, 5), (3, 0), (4, 2), (4, 1), (4, 6), (5, 3)]
YEARS = [2018, 2018, 2019, 2019, 2020, 2020, 2020]
GROUPS = ["A", "B", "A", "B", "A", "B", "A"]


@pytest.fixture
def toy():
    ei = torch.tensor(EDGES).T
    year = torch.tensor(YEARS)
    lab = torch.tensor([0 if g == "A" else 1 for g in GROUPS])
    data = Data(x=torch.randn(7, 8, generator=torch.Generator().manual_seed(0)), edge_index=ei, year=year,
                edge_year=year[ei[0]], field=lab, subfield=lab, num_nodes=7)
    papers = pd.DataFrame({"node_idx": range(7), "openalex_id": [f"W{i}" for i in range(7)],
                           "year": YEARS, "selection_group": GROUPS})
    return data, papers
