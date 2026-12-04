"""Encoders and link predictors for reference prediction.

    z = Encoder(features, G_{y-1})          # "sage" | "gat" | "mlp" (text only, ignores edges)
    p(u cites v) = sigma(Decoder(z_u, z_v))  # "mlp" (proposal: MLP([z_u || z_v])) | "dot"

Query papers have no edges in the snapshot, so their embedding comes from their own features
only. Candidates are embedded from their features and their citation neighborhood.

Node features = SciBERT embedding standardized with statistics of the training-era papers,
optionally plus
  - the paper's age relative to the target year, (year - paper year) / 10, and
  - its in-degree inside the snapshot G_{y-1}, log(1 + #citations) / 4. Mean aggregation cannot
    count neighbors, so without this a GNN cannot see popularity, which alone is a strong
    baseline. A query is not in G_{y-1}, so its in-degree is always 0 (no leakage).
"""

from __future__ import annotations

import torch
import torch.nn as nn
import torch.nn.functional as F
from torch import Tensor
from torch_geometric.nn import GATConv, SAGEConv

ENCODERS = ("sage", "gat", "mlp")
DECODERS = ("mlp", "dot")


class Encoder(nn.Module):
    def __init__(self, in_dim: int, hidden: int = 256, out_dim: int = 256, layers: int = 2,
                 kind: str = "sage", heads: int = 4, dropout: float = 0.2, aggr: str = "mean"):
        super().__init__()
        if kind not in ENCODERS:
            raise ValueError(f"encoder must be one of {ENCODERS}, got {kind!r}")
        self.kind, self.dropout = kind, dropout
        dims = [in_dim] + [hidden] * (layers - 1) + [out_dim]
        self.convs = nn.ModuleList()
        for i, (a, b) in enumerate(zip(dims[:-1], dims[1:])):
            last = i == layers - 1
            if kind == "sage":
                self.convs.append(SAGEConv(a, b, aggr=aggr))
            elif kind == "gat":
                h = 1 if last else heads
                if b % h:
                    raise ValueError(f"hidden size {b} must be divisible by heads={h}")
                self.convs.append(GATConv(a, b // h, heads=h, concat=True, dropout=dropout))
            else:
                self.convs.append(nn.Linear(a, b))

    def forward(self, x: Tensor, edge_index: Tensor) -> Tensor:
        for i, conv in enumerate(self.convs):
            x = F.dropout(x, self.dropout, self.training)
            x = conv(x) if self.kind == "mlp" else conv(x, edge_index)
            if i < len(self.convs) - 1:
                x = F.relu(x)
        return x


class MLPDecoder(nn.Module):
    """sigma(MLP([z_u || z_v])) with one hidden layer.

    The first layer W [z_u || z_v] = W_u z_u + W_v z_v is split so full ranking costs one
    projection per node plus a cheap per-pair ReLU and dot product.
    """

    def __init__(self, dim: int, hidden: int = 256, dropout: float = 0.2):
        super().__init__()
        self.src = nn.Linear(dim, hidden)
        self.dst = nn.Linear(dim, hidden, bias=False)
        self.out = nn.Linear(hidden, 1)
        self.dropout = dropout

    def _head(self, h: Tensor) -> Tensor:
        return self.out(F.dropout(F.relu(h), self.dropout, self.training)).squeeze(-1)

    def forward(self, zu: Tensor, zv: Tensor) -> Tensor:
        """Aligned pairs: zu, zv [P, d] -> logits [P]."""
        return self._head(self.src(zu) + self.dst(zv))

    def score(self, zq: Tensor, z: Tensor, candidates: Tensor, chunk: int = 4096) -> Tensor:
        """zq [B, d] against z[candidates]; candidates [C] or [B, C] -> logits [B, C]."""
        a = self.src(zq).unsqueeze(1)  # [B, 1, H]
        if candidates.dim() == 1:
            b = self.dst(z[candidates])
            return torch.cat([self._head(a + b[i: i + chunk].unsqueeze(0))
                              for i in range(0, len(candidates), chunk)], dim=1)
        return torch.cat([self._head(a + self.dst(z[candidates[:, i: i + chunk]]))
                          for i in range(0, candidates.size(1), chunk)], dim=1)


class DotDecoder(nn.Module):
    def forward(self, zu: Tensor, zv: Tensor) -> Tensor:
        return (zu * zv).sum(-1)

    def score(self, zq: Tensor, z: Tensor, candidates: Tensor, chunk: int = 0) -> Tensor:
        zc = z[candidates]
        return zq @ zc.T if candidates.dim() == 1 else torch.einsum("bd,bcd->bc", zq, zc)


class LinkModel(nn.Module):
    def __init__(self, x_mean: Tensor, x_std: Tensor, encoder: str = "sage", decoder: str = "mlp",
                 hidden: int = 256, layers: int = 2, heads: int = 4, dropout: float = 0.2, use_age: bool = True,
                 use_degree: bool = False, aggr: str = "mean"):
        super().__init__()
        if decoder not in DECODERS:
            raise ValueError(f"decoder must be one of {DECODERS}, got {decoder!r}")
        self.register_buffer("x_mean", x_mean)
        self.register_buffer("x_std", x_std)
        self.use_age, self.use_degree = use_age, use_degree
        in_dim = x_mean.numel() + int(use_age) + int(use_degree)
        self.encoder = Encoder(in_dim, hidden, hidden, layers, encoder, heads, dropout, aggr)
        self.decoder = MLPDecoder(hidden, hidden, dropout) if decoder == "mlp" else DotDecoder()

    def features(self, x: Tensor, paper_year: Tensor, target_year: int, in_degree: Tensor | None = None) -> Tensor:
        h = [(x - self.x_mean) / self.x_std]
        if self.use_age:
            h.append((target_year - paper_year).clamp(min=0).float().unsqueeze(1) / 10)
        if self.use_degree:
            if in_degree is None:
                raise ValueError("use_degree=True needs the snapshot in-degree")
            h.append(torch.log1p(in_degree.float()).unsqueeze(1) / 4)
        return torch.cat(h, dim=1)

    def encode(self, x: Tensor, paper_year: Tensor, edge_index: Tensor, target_year: int,
               in_degree: Tensor | None = None) -> Tensor:
        return self.encoder(self.features(x, paper_year, target_year, in_degree), edge_index)
