"""Unit tests for the v0 context-graph agent."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.agent.context import ContextGraph, MasterGraph  # noqa: E402
from src.agent.episode import run_episode  # noqa: E402
from src.agent.policies import RandomPolicy  # noqa: E402


def tiny_master() -> MasterGraph:
    # 0 --cites--> 1 --cites--> 2 ; 0 --cites--> 2
    # undirected neighbors: 0:{1,2}, 1:{0,2}, 2:{0,1}
    return MasterGraph(
        years=np.array([2018, 2019, 2020]),
        fields=np.array(["CS", "Bio", "CS"]),
        titles=np.array(["First", "Second", "Third"]),
        ids=np.array(["W1", "W2", "W3"]),
        neighbors=[[1, 2], [0, 2], [0, 1]],
        edge_index=np.array([[0, 1, 0], [1, 2, 2]], dtype=np.int64),
        num_nodes=3,
    )


def test_read_and_expand_invariants():
    master = tiny_master()
    ctx = ContextGraph(master=master)
    ctx.init_from_seeds([0])
    assert ctx.frontier == {0} and ctx.read == set()
    assert set(ctx.graph.nodes) == {0}

    info = ctx.read_and_expand(0)
    assert 0 in ctx.read and 0 not in ctx.frontier
    assert ctx.frontier == {1, 2}
    assert set(ctx.graph.nodes) == {0, 1, 2}
    assert ctx.graph.has_edge(0, 1) and ctx.graph.has_edge(0, 2)
    assert info["n_read"] == 1 and info["n_frontier"] == 2

    ctx.read_and_expand(1)
    assert ctx.read == {0, 1}
    assert ctx.frontier == {2}
    assert ctx.graph.nodes[0]["state"] == "read"
    assert ctx.graph.nodes[2]["state"] == "frontier"


def test_cannot_read_unknown_node():
    ctx = ContextGraph(master=tiny_master())
    ctx.init_from_seeds([0])
    with pytest.raises(ValueError):
        ctx.read_and_expand(2)


def test_random_episode_writes_progression(tmp_path):
    master = tiny_master()
    summary = run_episode(
        master,
        seeds=[0],
        budget=3,
        out_dir=tmp_path,
        policy=RandomPolicy(),
        rng=np.random.default_rng(1),
    )
    assert summary["steps_run"] == 3
    assert (tmp_path / "step_00.png").exists()
    assert (tmp_path / "step_03.png").exists()
    assert (tmp_path / "episode.gif").exists()
    assert (tmp_path / "progression.png").exists()
    assert (tmp_path / "history.json").exists()
    assert (tmp_path / "final.graphml").exists()
    assert summary["final"]["n_read"] == 3
