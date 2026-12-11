"""Plot measured results from run_ppo_embedding_ablation.py."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("summary", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    data = json.loads(args.summary.read_text())
    metrics = data["metrics"]
    labels = list(metrics)
    means = [metrics[m]["mean_distinct_facets_per_10_reads"] for m in labels]
    cis = [metrics[m]["ci95_facets_per_10_reads"] for m in labels]
    low = np.array([max(0, mean - ci[0]) for mean, ci in zip(means, cis)])
    high = np.array([max(0, ci[1] - mean) for mean, ci in zip(means, cis)])
    colors = ["#087771" if m == "sage" else "#2878a5" for m in labels]

    mpl.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 9,
        "axes.labelcolor": "#536877", "axes.edgecolor": "#d9e1e4",
        "xtick.color": "#172d42", "ytick.color": "#536877",
        "figure.facecolor": "white", "savefig.facecolor": "white", "pdf.fonttype": 42,
    })
    fig, ax = plt.subplots(figsize=(10.5, 6.5))
    fig.subplots_adjust(left=0.11, right=0.98, top=0.80, bottom=0.20)
    fig.suptitle("PPO evidence yield by embedding rank input", x=0.07, y=0.95,
                 ha="left", color="#172d42", fontsize=17, fontweight="bold")
    fig.text(0.072, 0.88,
             "Mean distinct question facets supported by cited findings within the first 10 reads",
             color="#536877", fontsize=9.5)
    x = np.arange(len(labels))
    bars = ax.bar(x, means, color=colors, width=0.68, zorder=3)
    ax.errorbar(x, means, yerr=np.array([low, high]), fmt="none", ecolor="#172d42",
                elinewidth=1.1, capsize=4, zorder=4)
    for bar, value in zip(bars, means):
        ax.annotate(f"{value:.2f}", (bar.get_x() + bar.get_width() / 2, value),
                    xytext=(0, 5), textcoords="offset points", ha="center", va="bottom",
                    color="#172d42", fontsize=8.5)
    ax.set_xticks(x, [m.upper() if m == "sage" else m.title() for m in labels])
    ax.set_ylabel("Distinct supported facets per 10-read run")
    ax.set_ylim(0, max(0.5, max(ci[1] for ci in cis) * 1.25))
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#d9e1e4", linewidth=0.8)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    fig.text(0.11, 0.10,
             "Whiskers: 95% hierarchical bootstrap intervals over training seeds and held-out topic families.",
             color="#536877", fontsize=8.5)
    fig.text(0.11, 0.06,
             "All methods share candidate retrieval, LLM screening, PPO architecture, reward rubric, and 20 held-out questions.",
             color="#536877", fontsize=8.5)
    target = args.out or args.summary.parent / "evidence-efficiency-at-10"
    target.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(target.with_suffix(".png"), dpi=300, bbox_inches="tight")
    fig.savefig(target.with_suffix(".pdf"), bbox_inches="tight")
    plt.close(fig)
    print(target.with_suffix(".png"))


if __name__ == "__main__":
    main()
