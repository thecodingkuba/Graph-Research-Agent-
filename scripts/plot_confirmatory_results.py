"""Render the paired study and its follow-ups directly from measured results."""

from pathlib import Path
import json

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import FuncFormatter
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "agent_outputs/confirmatory-20261209"
FIG = ROOT / "agent_outputs/current"
NAVY = "#173858"
TEAL = "#087a75"
BLUE = "#427dac"
GOLD = "#b36228"
GREY = "#5c6875"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.labelcolor": GREY,
        "xtick.color": GREY,
        "ytick.color": NAVY,
        "axes.titlecolor": NAVY,
        "text.color": NAVY,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
    }
)


def read(p):
    return json.loads((OUT / p).read_text())


def pref(fig, title, subtitle):
    fig.text(0.06, 0.952, title, fontsize=23, fontweight="bold", va="top")
    fig.text(0.06, 0.895, subtitle, fontsize=11, color=GREY, va="top")


def sub(ax, title):
    ax.set_title(title, loc="left", fontweight="bold", fontsize=13, pad=12)


def pdfree(fig, name):
    FIG.mkdir(exist_ok=True, parents=True)
    fig.savefig(FIG / name, dpi=175, facecolor="white", bbox_inches="tight", pad_inches=0.26)
    plt.close(fig)


def horizontal(ax, labels, data, colors, maxx, extra=None):
    y = np.arange(len(labels))
    ax.barh(y, data, color=colors, height=0.52)
    for i, v in enumerate(data):
        lab = f"{v:.1f}%" if extra is None else extra[i]
        ax.text(v + 0.017 * maxx, i, lab, va="center", fontsize=10, fontweight="bold")
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlim(0, maxx)
    ax.tick_params(axis="both", length=0)
    ax.grid(axis="x", color="#e5eaf0")
    ax.set_axisbelow(True)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:g}%"))


def main_chart():
    methods = read("retrieval-results.json")["methods"]
    p = read("primary-results.json")
    fig = plt.figure(figsize=(13, 8.6))
    pref(
        fig,
        "Finding papers and producing supported answers",
        "LitSearch transfer study  •  524 questions in 476 source groups  •  240 paired agent questions  •  eight reads maximum",
    )
    g = fig.add_gridspec(
        2, 2, left=0.21, right=0.95, bottom=0.14, top=0.80, hspace=0.72, wspace=0.83, height_ratios=[1, 1]
    )
    ax = fig.add_subplot(g[0, 0])
    sub(ax, "Relevant paper in the first eight")
    names = ["bm25", "ppo", "supervised", "fused-sage"]
    horizontal(
        ax,
        ["BM25", "Wide PPO", "Wide supervised", "Fused GraphSAGE"],
        [100 * methods[k]["hit8"] for k in names],
        [TEAL, BLUE, BLUE, NAVY],
        75,
    )
    ax.set_xticks([0, 25, 50, 75])
    ax = fig.add_subplot(g[0, 1])
    sub(ax, "Source-grounded answer")
    configs = [
        ("ranked", "original"),
        ("ranked", "repaired"),
        ("wide-ppo", "original"),
        ("wide-ppo", "repaired"),
    ]
    corrected = read("quote-fix-results.json")["conditions"]
    levels = np.arange(4)
    for offset, color, key, label in [
        (-0.16, BLUE, "original_grounded", "Registered grade"),
        (0.16, TEAL, "corrected_grounded", "After quote fix"),
    ]:
        counts = [corrected[x + "/" + y][key] for x, y in configs]
        rates = np.array(counts) * (100 / 240)
        ax.barh(levels + offset, rates, height=0.26, color=color, label=label)
        for i, (n, v) in enumerate(zip(counts, rates)):
            ax.text(v + 0.22, i + offset, f"{n}/240", fontsize=8.5, va="center", color=color)
    ax.set_yticks(
        levels, ["Ranked · original", "Ranked · evidence-first", "PPO · original", "PPO · evidence-first"]
    )
    ax.invert_yaxis()
    ax.set_xlim(0, 12.5)
    ax.set_xticks([0, 5, 10])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:g}%"))
    ax.tick_params(length=0)
    ax.grid(axis="x", color="#e5eaf0")
    ax.set_axisbelow(True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.13), ncols=2, frameon=False, fontsize=8)
    ax = fig.add_subplot(g[1, :])
    sub(ax, "Paired differences with simultaneous 98.33% intervals")
    ax.axvspan(-5, 5, color="#eaf2f4", zorder=0)
    ax.axvline(0, color="#6f7f89", lw=1)
    for row, (key, col) in enumerate([("R2", TEAL), ("R1", BLUE), ("A1", GOLD)]):
        r = p[key]
        v = r["delta"] * 100
        lo, hi = np.array(r["simultaneous_ci"]) * 100
        ax.plot([lo, hi], [row, row], color=col, lw=3, solid_capstyle="round")
        ax.scatter([v], [row], s=62, c=col, zorder=4)
        ax.text(
            32,
            row,
            f"{v:+.2f}  [{lo:+.2f}, {hi:+.2f}]",
            va="center",
            fontsize=10.5,
            color=col,
            fontweight="bold",
        )
    ax.set_yticks(
        range(3),
        [
            "Supervised over fused GraphSAGE¹",
            "PPO over supervised¹",
            "PPO + evidence-first over ranked + original²",
        ],
    )
    ax.set_ylim(2.55, -0.6)
    ax.set_xlim(-6, 46)
    ax.set_xticks([-5, 0, 5, 10, 15, 20, 25, 30])
    ax.set_xlabel("Percentage-point difference")
    ax.tick_params(axis="both", length=0)
    fig.text(
        0.06,
        0.064,
        "¹ Labeled paper among the first eight.  ² Verified finding citing a labeled paper and at least 75% plausible reads.",
        fontsize=9.5,
        color=GREY,
    )
    fig.text(
        0.06,
        0.032,
        "Shading marks the prespecified ±5-point range. Paired intervals resample independent source groups.",
        fontsize=9.5,
        color=GREY,
    )
    pdfree(fig, "confirmatory-results.png")


def heat(ax, data, rows, cols, title):
    cmap = LinearSegmentedColormap.from_list(
        "coverage", ["#f1f5f6", "#c2e2de", "#60ada9", "#146d73", "#153d59"]
    )
    arr = np.asarray(data)
    ax.imshow(arr, cmap=cmap, vmin=0, vmax=75, aspect="auto", interpolation="nearest")
    ax.set_yticks(range(len(rows)), rows)
    ax.set_xticks(range(len(cols)), cols)
    ax.xaxis.tick_top()
    ax.tick_params(length=0, pad=5)
    for i in range(len(rows)):
        for j in range(len(cols)):
            ax.text(
                j,
                i,
                f"{arr[i, j]:.1f}",
                ha="center",
                va="center",
                fontsize=9,
                color="white" if arr[i, j] > 45 else NAVY,
            )
    ax.set_title(title, fontsize=13, loc="left", pad=14, fontweight="bold")
    for ys in np.arange(0.5, len(rows) - 0.5):
        ax.axhline(ys, color="white", lw=0.8)
    for xs in np.arange(0.5, len(cols) - 0.5):
        ax.axvline(xs, color="white", lw=0.8)


def graph_chart():
    m = read("retrieval-results.json")["methods"]
    s = read("secondary-results.json")
    a = s["methods"]
    n = s["complete_paired"]
    fig = plt.figure(figsize=(14, 10))
    pref(
        fig,
        "Which graph surfaces helped?",
        "Each cell is a percentage. The two panels use different questions, denominators and tasks.",
    )
    g = fig.add_gridspec(
        2,
        2,
        left=0.185,
        right=0.965,
        top=0.80,
        bottom=0.105,
        wspace=0.67,
        hspace=0.62,
        width_ratios=[1.1, 1],
        height_ratios=[1, 0.6],
    )
    ax = fig.add_subplot(g[:, 0])
    labels = {
        "bm25": "BM25",
        "ppo": "Wide PPO",
        "supervised": "Wide supervised",
        "pretrained-title": "Pretrained title ranker",
        "citation-fusion": "Text + citations",
        "text-fusion": "Hybrid text",
        "fused-mlp": "Fused MLP",
        "fused-sage": "Fused GraphSAGE",
        "walk-fusion": "Fused DeepWalk",
        "fused-gat": "Fused GAT",
        "deepwalk-neighbors": "DeepWalk neighbors",
        "gat-neighbors": "GAT neighbors",
        "cosine": "SciBERT cosine",
        "sage-neighbors": "GraphSAGE neighbors",
        "adamic": "Adamic–Adar",
        "common": "Common neighbors",
        "mlp-neighbors": "MLP neighbors",
        "sage-decoder": "GraphSAGE decoder",
        "gat-decoder": "GAT decoder",
        "ppr": "Personalized PageRank",
        "mlp-decoder": "MLP decoder",
        "degree": "Citation degree",
        "pagerank": "Global PageRank",
        "random": "Random",
    }
    order = sorted(labels, key=lambda name: -m[name]["hit8"])
    heat(
        ax,
        [[m[k]["hit" + str(c)] * 100 for c in (1, 5, 8, 20)] for k in order],
        [labels[k] for k in order],
        ["Hit@1", "Hit@5", "Hit@8", "Hit@20"],
        "Static retrieval  ·  476 groups",
    )
    b = fig.add_subplot(g[0, 1])
    ar = {
        "ranked": "Screened GraphSAGE",
        "wide-ppo": "PPO · GraphSAGE",
        "wide-supervised": "Supervised · GraphSAGE",
        "wide-text": "PPO · hybrid text",
        "wide-citation": "PPO · citations",
        "wide-walk": "PPO · DeepWalk",
        "wide-mlp": "PPO · MLP",
        "wide-gat": "PPO · GAT",
    }
    heat(
        b,
        [
            [
                100 * a[k]["read_gold"] / n,
                100 * a[k]["original"]["grounded"] / n,
                100 * a[k]["repaired"]["grounded"] / n,
            ]
            for k in ar
        ],
        list(ar.values()),
        ["Source\nread", "Original\npass", "Evidence-first\npass"],
        f"Adaptive agent  ·  {n} paired questions",
    )
    c = fig.add_subplot(g[1, 1])
    c.axis("off")
    c.text(0, 0.94, "How to read the comparisons", fontweight="bold", fontsize=13, transform=c.transAxes)
    c.text(
        0,
        0.78,
        "The static test ranks once from the original query.\nNeighbor-only models expand from five anchors.\nFusion can return the anchors themselves.\n\nIn the adaptive test, each paper changes the\nsearch context. Every row uses the same questions\nand an eight-read budget. The two writers see\nthe same opened papers within each row.",
        fontsize=10.6,
        linespacing=1.45,
        va="top",
        transform=c.transAxes,
    )
    fig.text(
        0.065,
        0.04,
        "PPO and supervised static rates average three seeds within each question. Adaptive pass columns use the registered grader. The main figure also shows the quote correction.",
        fontsize=9,
        color=GREY,
    )
    pdfree(fig, "confirmatory-graph-surfaces.png")


def robustness_chart():
    rep = read("replication-results.json")
    seed = read("seed-stress-results.json")
    ft = read("fulltext-results.json")
    fig = plt.figure(figsize=(13.5, 8))
    pref(
        fig,
        "Retrieval replication and reader checks",
        "Fresh scientific search logs, repeated policy training, and a separate scientific question-answering benchmark",
    )
    g = fig.add_gridspec(2, 2, left=0.14, right=0.96, bottom=0.13, top=0.80, wspace=0.40, hspace=0.69)
    ax = fig.add_subplot(g[0, :])
    sub(ax, "Labeled paper in the first eight on fresh search logs")
    colors = [NAVY, BLUE, TEAL, GOLD]
    labels = ["Fused GraphSAGE", "Wide PPO", "BM25", "Lexical + PPO"]
    for ci, dataset in enumerate(["external", "native"]):
        methods = rep["corpora"][dataset]["methods"]
        for k, (name, color) in enumerate(zip(["fused", "ppo", "bm25", "reserve"], colors)):
            x = ci + (k - 1.5) * 0.17
            y = 100 * methods[name]["hit8"]
            ax.bar(x, y, width=0.155, color=color, label=labels[k] if ci == 0 else None)
            ax.text(x, y + 2, f"{y:.1f}", ha="center", fontsize=9, fontweight="bold")
    ax.set_xticks(
        [0, 1],
        [
            f"External graph · {rep['corpora']['external']['n']} questions",
            f"Native graph · {rep['corpora']['native']['n']} questions",
        ],
    )
    ax.set_ylim(0, 99)
    ax.set_yticks([0, 25, 50, 75])
    ax.legend(frameon=False, ncols=4, loc="center", bbox_to_anchor=(0.5, 1.03), fontsize=9)
    ax.tick_params(length=0)
    ax = fig.add_subplot(g[1, 0])
    sub(ax, "PPO gain over supervised for 15 training seeds")
    vals = [100 * q["delta"] for q in seed["seeds"]]
    ax.axhline(0, color=GREY, lw=1)
    ax.scatter(range(15), vals, color=TEAL, s=38)
    ax.set_xticks([0, 3, 6, 9, 12, 14])
    ax.set_xlabel("Training seed")
    ax.set_ylabel("Hit@8 difference (points)")
    ax.set_ylim(-0.51, 0.51)
    ax.grid(axis="y", color="#e8edf0")
    ax.set_axisbelow(True)
    ax = fig.add_subplot(g[1, 1])
    sub(ax, "Answer token F1 against human references")
    f = ft["summary"]
    v = [100 * f[k]["f1"]["mean"] for k in ("abstract", "expanded")]
    horizontal(ax, ["Abstract only", "+ 3 body passages"], v, [BLUE, TEAL], max(30, max(v) * 1.35))
    ax.set_xlabel("QASPER · correct paper provided")
    fig.text(
        0.06,
        0.032,
        "Lexical + PPO alternates unique papers from BM25 and the trained selector. QASPER holds the paper fixed to isolate the reader.",
        fontsize=9.5,
        color=GREY,
    )
    pdfree(fig, "confirmatory-robustness.png")


def online_chart():
    online = read("online-results.json")
    fit = read("online-training.json")
    fig = plt.figure(figsize=(13, 7.4))
    pref(
        fig,
        "Does training on a real reading trajectory help?",
        "Six on-policy updates per seed  •  1,152 native training sessions  •  236 paired external test questions",
    )
    grid = fig.add_gridspec(2, 2, left=0.16, right=0.96, top=0.77, bottom=0.16, hspace=0.92, wspace=0.55)
    ax = fig.add_subplot(grid[0, 0])
    sub(ax, "Source found during training")
    for seed, col in enumerate((TEAL, BLUE, GOLD)):
        points = [100 * fit[f"update-{i}-s{seed}"]["clicked_read"] / 64 for i in range(1, 7)]
        ax.plot(range(1, 7), points, marker="o", ms=4, color=col, label=f"Seed {seed}")
    ax.set_xticks(range(1, 7))
    ax.set_xlabel("Update · 64 fresh queries each")
    ax.set_ylabel("Sessions (%)")
    ax.set_ylim(55, 93)
    ax.legend(frameon=False, ncols=3, fontsize=8, loc="upper left")
    ax.grid(axis="y", color="#e5eaf0")
    ax.set_axisbelow(True)
    ax = fig.add_subplot(grid[0, 1])
    sub(ax, "Source recovery as the agent reads")
    for arm, color, label in [("wide-initial", BLUE, "Starting PPO"), ("wide-online", TEAL, "Online PPO")]:
        counts = np.asarray(online["source_found_by_read"][arm])
        ax.plot(range(1, 9), 100 * counts / 236, marker="o", ms=4, color=color, label=label,
                ls="--" if arm == "wide-initial" else "-")
    ax.set_xticks(range(1, 9))
    ax.set_xlabel("Papers opened")
    ax.set_ylabel("Test questions (%)")
    ax.set_ylim(0, 80)
    ax.legend(frameon=False, ncols=2, fontsize=8, loc="upper left")
    ax.grid(axis="y", color="#e5eaf0")
    ax.set_axisbelow(True)
    ax = fig.add_subplot(grid[1, :])
    sub(ax, "Paired external test · final online PPO minus its frozen starting policy")
    measures = [("read_gold", "Opened a labeled source"), ("grounded", "Source-grounded answer")]
    ds = [online["test_effects"][k] for k, _ in measures]
    lows = [r["ci95"][0] * 100 for r in ds]
    highs = [r["ci95"][1] * 100 for r in ds]
    l = min(-7, min(lows) - 1)
    h = max(7, max(highs) + 1)
    w = h - l
    ax.axvline(0, color=GREY, lw=1)
    ax.axvspan(-5, 5, color="#ecf3f5")
    for i, r in enumerate(ds):
        col = [TEAL, GOLD][i]
        v = r["delta"] * 100
        ax.plot([lows[i], highs[i]], [i, i], lw=3, color=col)
        ax.scatter([v], [i], s=50, color=col, zorder=3)
        ax.text(
            h + 0.035 * w,
            i,
            f"{v:+.2f} [{lows[i]:+.2f}, {highs[i]:+.2f}] points",
            va="center",
            fontsize=10,
            color=col,
        )
    ax.set_xlim(l, h + 0.44 * w)
    ax.set_ylim(1.45, -0.45)
    ax.set_yticks(range(2), [v for _, v in measures])
    ax.set_xlabel("Percentage-point difference with paired 95% interval")
    ax.tick_params(length=0)
    fig.text(
        0.06,
        0.045,
        "Training questions differ at each update. The external comparison uses identical queries, seed assignments, graph surfaces and eight-read budgets.",
        color=GREY,
        fontsize=9.5,
    )
    pdfree(fig, "confirmatory-online-ppo.png")


if __name__ == "__main__":
    main_chart()
    graph_chart()
    robustness_chart()
    if (OUT / "online-results.json").exists():
        online_chart()
