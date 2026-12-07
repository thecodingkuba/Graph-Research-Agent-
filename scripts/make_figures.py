"""Figures for the write-up, from the 50k build and the finished runs.

    python scripts/make_figures.py                      # all figures -> figures/*.pdf and *.png
    python scripts/make_figures.py --only network degree

Figures
  dataset    citation edges per year, and the share that crosses groups (two panels, one axis each)
  degree     in-degree distribution (CCDF, log-log) per group
  network    the 400 most-cited papers (clean view, src/data/viz.py), force-directed layout
  linkpred   test MRR with 95% bootstrap CIs, all vs cross links: baselines, heuristics, models
  ablations  GraphSAGE + degree vs its direction / age ablations (if the runs exist)

Every figure is drawn from the data on disk; nothing is simulated. Colors are the validated
categorical slots 1-3 (blue = ML, orange = comp-bio, aqua = cross-group), which pass the
colorblind checks as a set; models vs baselines use one hue plus gray.
"""

from __future__ import annotations

import argparse
import glob
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import torch  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data import graph, splits as sp, viz  # noqa: E402
from src.eval import baselines as bl, metrics  # noqa: E402

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID, AXIS, MUTED = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#9c9c9c"
GROUP_COLOR = {"ml": BLUE, "compbio": ORANGE}
GROUP_NAME = {"ml": "Machine learning", "compbio": "Computational biology"}


def style():
    plt.rcParams.update({
        "font.family": "sans-serif", "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 9, "axes.edgecolor": AXIS, "axes.linewidth": 0.8, "axes.labelcolor": INK2,
        "axes.titlesize": 10, "axes.titleweight": "bold", "axes.titlecolor": INK, "axes.titlelocation": "left",
        "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
        "grid.linewidth": 0.6, "axes.axisbelow": True, "xtick.color": INK2, "ytick.color": INK2,
        "xtick.major.size": 0, "ytick.major.size": 0, "legend.frameon": False, "legend.fontsize": 8,
        "figure.dpi": 150, "savefig.dpi": 300, "savefig.bbox": "tight", "pdf.fonttype": 42})


def save(fig, out: Path, name: str):
    out.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(out / f"{name}.{ext}", facecolor="white")
    plt.close(fig)
    print(f"wrote {out / name}.pdf / .png")


# --- dataset ------------------------------------------------------------------------------------
def fig_dataset(data, papers, out):
    ey = data.edge_year.numpy()
    g = papers.selection_group.to_numpy()
    ei = data.edge_index.numpy()
    cross = g[ei[0]] != g[ei[1]]
    years = np.arange(ey.min(), ey.max() + 1)
    n = np.array([(ey == y).sum() for y in years])
    share = np.array([cross[ey == y].mean() * 100 for y in years])
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.6))
    a.bar(years, n / 1000, width=0.72, color=BLUE)
    a.set_title("Citation edges by citing year")
    a.set_ylabel("edges (thousands)")
    a.grid(axis="x", visible=False)
    b.plot(years, share, color=AQUA, lw=2, marker="o", ms=4.5, mfc=AQUA, mec="white", mew=1)
    b.set_title("Share of edges that cross groups")
    b.set_ylabel("cross-group edges (%)")
    b.set_ylim(0, share.max() * 1.25)
    b.annotate(f"{share[-1]:.1f}%", (years[-1], share[-1]), xytext=(0, 7), textcoords="offset points",
               ha="center", color=INK, fontsize=8)
    for ax in (a, b):
        ax.set_xticks(years[::2])
    fig.text(0, -0.04, f"50k build: {data.num_nodes:,} papers (2,500 per year per group), {len(ey):,} edges. "
             "An edge's year is the citing paper's year.", color=INK2, fontsize=7.5)
    fig.tight_layout()
    save(fig, out, "dataset")


# --- degree -------------------------------------------------------------------------------------
def fig_degree(data, papers, out):
    indeg = torch.bincount(data.edge_index[1], minlength=data.num_nodes).numpy()
    fig, ax = plt.subplots(figsize=(3.6, 2.8))
    for grp in ("ml", "compbio"):
        d = np.sort(indeg[papers.selection_group.to_numpy() == grp])
        d = d[d > 0]
        x = np.unique(d)
        ccdf = np.array([(d >= v).mean() for v in x])
        ax.loglog(x, ccdf, color=GROUP_COLOR[grp], lw=2, label=GROUP_NAME[grp])
    ax.set_title("In-degree distribution")
    ax.set_xlabel("citations received inside the dataset, k")
    ax.set_ylabel("share of papers with ≥ k")
    ax.legend(loc="lower left")
    fig.tight_layout()
    save(fig, out, "degree")


# --- network ------------------------------------------------------------------------------------
def spring_layout(n, src, dst, iters=600, gravity=0.08, seed=0):
    """Fruchterman-Reingold layout in numpy (no extra dependency), with a weak pull toward the
    center instead of walls, so loosely connected papers stay near the plot; returns [n, 2] in [0, 1]."""
    rng = np.random.default_rng(seed)
    pos = rng.random((n, 2)) - 0.5
    k = 1.0 / np.sqrt(n)
    t = 0.05
    for _ in range(iters):
        delta = pos[:, None, :] - pos[None, :, :]
        dist = np.linalg.norm(delta, axis=-1) + 1e-9
        disp = (delta / dist[..., None] * (k * k / dist)[..., None]).sum(1)  # repulsion
        d = pos[src] - pos[dst]
        l = np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
        f = d / l * (l * l / k)  # attraction along edges
        np.add.at(disp, src, -f)
        np.add.at(disp, dst, f)
        disp -= gravity * pos * np.linalg.norm(pos, axis=1, keepdims=True) / k  # pull toward the center
        length = np.linalg.norm(disp, axis=1, keepdims=True) + 1e-9
        pos += disp / length * np.minimum(length, t)
        t = max(t * 0.993, 0.002)
    pos -= pos.min(0)
    return pos / pos.max(0)


def fig_network(data, papers, out, top=400):
    nodes, edges, _ = viz.clean_view(data, papers, languages=["en"])
    nodes, edges = viz.top_subgraph(nodes, edges, top)
    src, dst = edges.source.to_numpy(), edges.target.to_numpy()
    pos = spring_layout(len(nodes), src, dst)
    fig, ax = plt.subplots(figsize=(7.2, 6.2))
    within = ~edges.cross.to_numpy()
    for mask, color, lw, alpha, z in ((within, MUTED, 0.3, 0.35, 1), (~within, AQUA, 0.7, 0.8, 2)):
        for s, d in zip(src[mask], dst[mask]):
            ax.plot(*zip(pos[s], pos[d]), color=color, lw=lw, alpha=alpha, zorder=z, solid_capstyle="round")
    size = 8 + 120 * np.sqrt(nodes.in_degree.to_numpy() / nodes.in_degree.max())
    colors = nodes.group.map(GROUP_COLOR).to_numpy()
    ax.scatter(pos[:, 0], pos[:, 1], s=size, c=colors, edgecolors="white", linewidths=0.6, zorder=3)
    placed = []  # selective direct labels: most-cited papers, skipping any that would collide
    for _, r in nodes.sort_values("in_degree", ascending=False).iterrows():
        x, y = pos[r.id]
        if any(abs(x - px) < 0.22 and abs(y - py) < 0.05 for px, py in placed):
            continue
        placed.append((x, y))
        ax.annotate(viz.display_title(r.title, 36), (x, y), xytext=(6, 4), textcoords="offset points",
                    fontsize=6.8, color=INK, zorder=4,
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))
        if len(placed) == 6:
            break
    handles = [plt.Line2D([], [], marker="o", ls="", ms=6, mfc=GROUP_COLOR[g], mec="white", label=GROUP_NAME[g])
               for g in ("ml", "compbio")]
    handles += [plt.Line2D([], [], color=AQUA, lw=1.5, label=f"cross-group citation ({(~within).sum()})"),
                plt.Line2D([], [], color=MUTED, lw=1.5, label=f"within-group citation ({within.sum()})")]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0, 0), ncol=4, handlelength=1.6)
    ax.set_title(f"The most-cited papers ({top // 2} per group selected, {len(nodes)} in the connected core) "
                 "and their citations")
    ax.set_axis_off()
    fig.text(0.01, -0.02, "Node size: citations received inside the dataset. Clean view: duplicate versions "
             "merged, notices dropped, English only.", color=INK2, fontsize=7)
    save(fig, out, "network")


# --- link prediction ----------------------------------------------------------------------------
def boot_ci(v: np.ndarray, n_boot=2000, seed=0):
    rng = np.random.default_rng(seed)
    b = v[rng.integers(0, len(v), (n_boot, len(v)))].mean(1)
    return float(v.mean()), float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))


def method_rows(groups: dict[str, str], data, splits):
    """{label: {subset: (mean, lo, hi)}} on test full ranking, seeds averaged per query."""
    rows = {}
    for label, pattern in groups.items():
        dirs = sorted(d for d in glob.glob(str(ROOT / pattern)) if (Path(d) / "per_query.pt").exists())
        if not dirs:
            continue
        pq = [torch.load(Path(d) / "per_query.pt", weights_only=False)["test_full"] for d in dirs]
        rows[label] = {s: boot_ci(metrics.mean_over_runs([p[s] for p in pq])["mrr"].numpy()) for s in ("all", "cross")}
        rows[label]["seeds"] = len(dirs)
    return rows


def dot_panels(rows: dict, highlight: set, title: str, out: Path, name: str, note: str):
    labels = list(rows)
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 0.32 * len(labels) + 1.1), sharey=True)
    y = np.arange(len(labels))[::-1]
    for ax, subset, head in zip(axes, ("all", "cross"), ("All links", "Cross-group links")):
        for yi, lab in zip(y, labels):
            m, lo, hi = rows[lab][subset]
            c = BLUE if lab in highlight else MUTED
            ax.plot([lo, hi], [yi, yi], color=c, lw=2, solid_capstyle="round")
            ax.plot(m, yi, "o", ms=6, color=c, mec="white", mew=1)
            ax.annotate(f"{m:.3f}", (hi, yi), xytext=(5, 0), textcoords="offset points", va="center",
                        fontsize=7, color=INK)
        ax.set_title(head)
        ax.set_xlabel("test MRR (full ranking)")
        ax.set_xlim(0, max(rows[l][subset][2] for l in labels) * 1.18)
        ax.grid(axis="y", visible=False)
    axes[0].set_yticks(y, labels)
    fig.suptitle(title, x=0.0, ha="left", fontsize=10, fontweight="bold", color=INK, y=1.0)
    fig.text(0, -0.02, note, color=INK2, fontsize=7)
    fig.tight_layout()
    save(fig, out, name)


def fig_linkpred(data, papers, splits, out):
    rows = {}
    for label, make in (("random", bl.random_scores(data)), ("in-degree", bl.popularity(data)),
                        ("SciBERT cosine", bl.text_cosine(data))):
        r = metrics.evaluate(splits["tasks"]["test"], make, data, splits["labels"], mode="full", per_query=True)
        rows[label] = {s: boot_ci(r["per_query"][s]["mrr"].numpy()) for s in ("all", "cross")}
    heur = {"PageRank": "runs/heur_pagerank", "common neighbors (text kNN)": "runs/heur_common_neighbors",
            "Adamic-Adar (text kNN)": "runs/heur_adamic-adar",
            "personalized PageRank (text kNN)": "runs/heur_personalized_pagerank"}
    models = {"text-only MLP": "runs/mlp_s[0-9]", "MLP + degree": "runs/mlp_deg_s[0-9]",
              "GraphSAGE": "runs/sage_s[0-9]", "GraphSAGE + degree": "runs/sage_deg_s[0-9]",
              "GraphSAGE + degree + kNN query edges": "runs/sage_deg_knn100_s[0-9]"}
    rows.update(method_rows(heur, data, splits))
    rows.update(method_rows(models, data, splits))
    dot_panels(rows, set(models), "Reference prediction on the 50k build, test 2023–24", out, "linkpred",
               "Dots: mean over queries (models: averaged over 3 seeds per query). Bars: 95% bootstrap CI over "
               "queries. Blue: trained models; gray: baselines and graph heuristics.")


def fig_ablations(data, papers, splits, out):
    groups = {"GraphSAGE + degree": "runs/sage_deg_s[0-9]", "directed edges": "runs/sage_deg_directed_s[0-9]",
              "reversed edges": "runs/sage_deg_reverse_s[0-9]", "no age feature": "runs/sage_deg_noage_s[0-9]",
              "no degree feature": "runs/sage_s[0-9]"}
    rows = method_rows(groups, data, splits)
    if len(rows) < 2:
        print("skip ablations: runs not found")
        return
    dot_panels(rows, {"GraphSAGE + degree"}, "GraphSAGE + degree and its ablations, test 2023–24", out,
               "ablations", "Default: undirected edges, age and in-degree features. Each row averages 3 seeds per "
               "query. Bars: 95% bootstrap CI over queries.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data-dir", type=Path, default=ROOT / "data" / "processed_50k")
    p.add_argument("--out", type=Path, default=ROOT / "figures")
    p.add_argument("--only", nargs="+", default=None,
                   choices=["dataset", "degree", "network", "linkpred", "ablations"])
    args = p.parse_args()
    style()
    data, papers = graph.load_dataset(args.data_dir)
    splits = sp.load_splits(args.data_dir / "splits")
    figs = {"dataset": lambda: fig_dataset(data, papers, args.out),
            "degree": lambda: fig_degree(data, papers, args.out),
            "network": lambda: fig_network(data, papers, args.out),
            "linkpred": lambda: fig_linkpred(data, papers, splits, args.out),
            "ablations": lambda: fig_ablations(data, papers, splits, args.out)}
    for name in args.only or figs:
        figs[name]()


if __name__ == "__main__":
    main()
