"""Per-step drawings, contact sheet, and GIF of the growing context graph."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from PIL import Image

from .context import ContextGraph

READ_COLOR = "#1f6f8b"
FRONTIER_COLOR = "#c9a227"
PICK_COLOR = "#c0392b"
EDGE_COLOR = "#9aa0a6"


def draw_hk(
    ctx: ContextGraph,
    path: Path,
    *,
    step: int,
    budget: int,
    positions: dict[int, np.ndarray] | None = None,
    layout_seed: int = 0,
) -> dict[int, np.ndarray]:
    """Draw H_k and return updated node positions (stable across steps)."""
    G = ctx.graph
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if G.number_of_nodes() == 0:
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.set_axis_off()
        ax.set_title(f"step {step}/{budget} · empty")
        fig.savefig(path, dpi=120, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        return positions or {}

    pos = dict(positions or {})
    new_nodes = [n for n in G.nodes if n not in pos]
    if new_nodes:
        # Place new nodes near the centroid (or origin), then refine with spring.
        if pos:
            center = np.mean(np.stack(list(pos.values())), axis=0)
        else:
            center = np.zeros(2)
        for i, n in enumerate(sorted(new_nodes)):
            angle = 2 * np.pi * i / max(len(new_nodes), 1)
            pos[n] = center + 0.35 * np.array([np.cos(angle), np.sin(angle)])
        refined = nx.spring_layout(G, pos=pos, seed=layout_seed, iterations=50, k=1.2 / max(G.number_of_nodes() ** 0.5, 1))
        # Keep old nodes close to prior coords; accept refined for new ones.
        for n, xy in refined.items():
            if n in (positions or {}):
                pos[n] = 0.85 * np.asarray(positions[n]) + 0.15 * np.asarray(xy)
            else:
                pos[n] = np.asarray(xy)
    else:
        pos = {n: np.asarray(pos[n]) for n in G.nodes}

    read_nodes = [n for n in G.nodes if G.nodes[n].get("state") == "read"]
    frontier_nodes = [n for n in G.nodes if G.nodes[n].get("state") == "frontier"]
    pick = ctx.last_pick

    fig, ax = plt.subplots(figsize=(9, 7))
    ax.set_axis_off()
    nx.draw_networkx_edges(G, pos, ax=ax, arrows=True, arrowsize=10, edge_color=EDGE_COLOR, width=1.0, alpha=0.7)

    if frontier_nodes:
        nx.draw_networkx_nodes(
            G, pos, nodelist=frontier_nodes, ax=ax, node_color=FRONTIER_COLOR, node_size=320, edgecolors="white", linewidths=0.8
        )
    if read_nodes:
        nx.draw_networkx_nodes(
            G, pos, nodelist=read_nodes, ax=ax, node_color=READ_COLOR, node_size=420, edgecolors="white", linewidths=1.0
        )
    if pick is not None and G.has_node(pick):
        nx.draw_networkx_nodes(
            G, pos, nodelist=[pick], ax=ax, node_color=PICK_COLOR, node_size=560, edgecolors="black", linewidths=1.5
        )

    label_nodes = read_nodes if G.number_of_nodes() > 40 else list(G.nodes)
    labels = {n: G.nodes[n].get("title", str(n)) for n in label_nodes}
    nx.draw_networkx_labels(G, pos, labels=labels, ax=ax, font_size=7)

    chosen = ""
    if pick is not None and G.has_node(pick):
        chosen = G.nodes[pick].get("title", str(pick))
    ax.set_title(
        f"step {step}/{budget} · read={len(ctx.read)} · frontier={len(ctx.frontier)} · |E|={G.number_of_edges()}"
        + (f"\nchose: {chosen}" if chosen else ""),
        fontsize=11,
    )
    # Legend proxies
    ax.scatter([], [], c=READ_COLOR, s=60, label="read")
    ax.scatter([], [], c=FRONTIER_COLOR, s=60, label="frontier")
    ax.scatter([], [], c=PICK_COLOR, s=60, label="latest pick")
    ax.legend(loc="lower left", frameon=False, fontsize=8)

    fig.savefig(path, dpi=130, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return pos


def write_progression(frame_paths: list[Path], out_dir: Path, *, duration_ms: int = 700) -> tuple[Path, Path]:
    """Build episode.gif and progression.png contact sheet from step frames."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    frames = [Image.open(p).convert("RGB") for p in frame_paths if Path(p).exists()]
    if not frames:
        raise FileNotFoundError("no step frames to stitch")

    # Normalize sizes to the first frame.
    w, h = frames[0].size
    frames = [im.resize((w, h)) if im.size != (w, h) else im for im in frames]

    gif_path = out_dir / "episode.gif"
    frames[0].save(
        gif_path,
        save_all=True,
        append_images=frames[1:],
        duration=duration_ms,
        loop=0,
    )

    # Contact sheet: all frames if few, else first / quarters / last.
    n = len(frames)
    if n <= 12:
        idxs = list(range(n))
    else:
        idxs = sorted({0, n // 4, n // 2, (3 * n) // 4, n - 1})
    cols = min(len(idxs), 4)
    rows = int(np.ceil(len(idxs) / cols))
    sheet = Image.new("RGB", (cols * w, rows * h), (255, 255, 255))
    for i, fi in enumerate(idxs):
        r, c = divmod(i, cols)
        sheet.paste(frames[fi], (c * w, r * h))
    sheet_path = out_dir / "progression.png"
    sheet.save(sheet_path)
    return gif_path, sheet_path
