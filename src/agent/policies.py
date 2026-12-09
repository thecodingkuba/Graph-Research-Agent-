"""Agent policies. v0 ships RandomPolicy as the bad baseline."""

from __future__ import annotations

from typing import Protocol

import numpy as np

from .context import ContextGraph


class Policy(Protocol):
    def pick(self, ctx: ContextGraph, rng: np.random.Generator) -> int:
        """Choose a frontier node index to deep-dive next."""
        ...


class RandomPolicy:
    """Uniform random among frontier nodes — deliberately weak baseline."""

    def pick(self, ctx: ContextGraph, rng: np.random.Generator) -> int:
        if not ctx.frontier:
            raise RuntimeError("frontier is empty; nothing to pick")
        return int(rng.choice(sorted(ctx.frontier)))
