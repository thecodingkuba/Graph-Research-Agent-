"""Render the two-layer results figure from the project's recorded link and agent results."""

from __future__ import annotations

import gzip
import json
import re
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.ticker import PercentFormatter

ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "agent_outputs/confirmatory-20261209"
DEST = ROOT / "agent_outputs/current"
INK, SLATE, GRID = "#172d42", "#495e6b", "#d6dfe2"
TEAL, BLUE, OCHRE = "#087771", "#285d91", "#9d5519"


def read(name):
    return json.loads((STUDY / name).read_text())


def citation_rows():
    # The original multi-seed summaries are recorded in the README at publication precision.
    rows = {}
    for line in (ROOT / "README.md").read_text().splitlines():
        if line.startswith("|"):
            fields = [s.strip().replace("**", "") for s in line.strip("|").split("|")]
            rows.setdefault(fields[0], []).append(fields[1:])
    specifications = [
        ("Adamic–Adar", "Adamic-Adar"),
        ("Common neighbors", "common neighbors"),
        ("Personalized PageRank", "personalized PageRank"),
        ("GraphSAGE + degree + 100-NN", "+ kNN query edges, k = 100"),
        ("GraphSAGE + degree", "GraphSAGE + degree"),
        ("SciBERT cosine", "SciBERT cosine"),
        ("GraphSAGE", "GraphSAGE"),
        ("MLP + degree", "MLP + degree"),
        ("Text-only MLP", "text-only MLP"),
        ("In-degree", "in-degree"),
        ("PageRank", "PageRank"),
    ]
    data = []
    for name, key in specifications:
        # Four-column rows belong to the earlier 8k build. Only the 50k tables include deltas.
        records = []
        for fields in rows[key]:
            if len(fields) < 6:
                continue
            if fields[0] in {"1", "3", "—"}:
                fields = fields[1:]
            records.append(tuple(float(re.match(r"[\d.]+", v).group()) for v in fields[:4]))
        if len(set(records)) != 1:
            raise ValueError(f"Ambiguous recorded 50k citation results for {key}: {records}")
        data.append((name, records[0]))
    return data


def heading(fig, x, y, letter, title, scope):
    fig.text(x, y, letter, color=TEAL, fontsize=15, weight="bold", va="top")
    fig.text(x + .024, y, title, fontsize=15, weight="bold", va="top")
    fig.text(x, y - .028, scope, fontsize=9.2, color=SLATE, va="top")


def rule(fig, x, y, w):
    fig.add_artist(Line2D([x, x + w], [y, y], color=GRID, lw=.8, transform=fig.transFigure))


def citation_panel(fig):
    ax = fig.add_axes([.046, .538, .450, .275])
    ax.set(xlim=(0, 1), ylim=(0, 13.3))
    ax.axis("off")
    xcols = [.494, .640, .809, .953]
    for x, label in [(.567, "All citations"), (.881, "Cross-field citations")]:
        ax.text(x, 12.8, label, ha="center", size=10, weight="bold")
        ax.plot([x-.128, x+.121], [12.52]*2, color=GRID, lw=.9)
    ax.text(0, 11.77, "Method", color=SLATE, size=9, weight="bold")
    for x, label in zip(xcols, ["MRR", "R@50", "MRR", "R@50"]):
        ax.text(x, 11.77, label, color=SLATE, size=9, weight="bold", ha="center")
    rows = citation_rows()
    values = np.asarray([v for _, v in rows])
    largest = values.max(axis=0)
    for i, (name, row) in enumerate(rows):
        y = 10.90-i
        if name.startswith("GraphSAGE + degree +"):
            ax.add_patch(Rectangle((-.006, y-.45), 1.012, .93, color="#eaf4f2", lw=0))
        for j, (x, v) in enumerate(zip(xcols, row)):
            best = v == largest[j]
            ax.text(x, y, f"{v:.3f}" if j % 2 == 0 else f"{100*v:.1f}%",
                    ha="center", va="center", size=9.7, color=TEAL if best else INK,
                    weight="bold" if best else "normal")
        ax.text(0, y, name, va="center", size=9.1,
                weight="bold" if name.startswith("GraphSAGE + degree +") else "normal")
    fig.text(.046, .533, "MRR rewards an early first hit. R@50 measures recall in the first 50 papers.",
             color=SLATE, size=9.0)
    fig.text(.046, .515, "100-NN adds the 100 nearest earlier papers by text similarity.", color=SLATE, size=9.0)
    fig.text(.046, .497, "Cross-field scores rank the other field for 2,106 of the 9,751 test papers.", color=SLATE, size=9.0)


def static_panel(fig):
    m = read("retrieval-results.json")["methods"]
    methods = [("bm25", "BM25"), ("ppo", "PPO reranker"), ("supervised", "Supervised reranker"),
               ("citation-fusion", "Text + citations"), ("text-fusion", "Hybrid text"),
               ("fused-sage", "Fused GraphSAGE"), ("walk-fusion", "Fused DeepWalk")]
    ax = fig.add_axes([.686, .584, .238, .205])
    y = np.arange(len(methods))
    ax.set(xlim=(0, 70), ylim=(len(methods)-.5, -.5), yticks=y,
           yticklabels=[v for _, v in methods], xticks=[0, 20, 40, 60])
    ax.xaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.grid(axis="x", color=GRID, lw=.7)
    ax.set_axisbelow(True)
    for i, (key, _) in enumerate(methods):
        pt = m[key]["hit8"]*100
        low, high = np.array(m[key]["hit8_ci"])*100
        c = TEAL if i == 0 else BLUE
        ax.plot([low, high], [i, i], color=c, lw=2)
        ax.scatter(pt, i, s=34, color=c, zorder=3)
        ax.text(71.8, i, f"{pt:.2f}%", va="center", size=9.6, clip_on=False,
                weight="bold" if i == 0 else "normal")
    ax.tick_params(axis="y", labelsize=10, pad=9)
    ax.set_xlabel("Questions with a labeled paper in the top eight", size=9.3, labelpad=6)
    fig.text(.539, .528, "Dots show Hit@8. Lines give 95% source-group bootstrap intervals.",
             color=SLATE, size=9.0)
    fig.text(.539, .509, "Each source group contributes equal weight.", color=SLATE, size=9.0)


def reading_panel(fig):
    r = read("secondary-results.json")["methods"]
    sample = read("secondary-protocol.json")["sample"]
    with gzip.open(STUDY / "quote-fix-cases.json.gz", "rt") as stream:
        grades = json.load(stream)
    methods = [("ranked", "GraphSAGE · screened ranking"), ("wide-supervised", "GraphSAGE · supervised"),
               ("wide-ppo", "GraphSAGE · PPO"), ("wide-text", "Hybrid text · PPO"),
               ("wide-citation", "Text + citations · PPO"), ("wide-walk", "DeepWalk fusion · PPO"),
               ("wide-mlp", "MLP fusion · PPO"), ("wide-gat", "GAT fusion · PPO")]
    ax = fig.add_axes([.046, .215, .450, .173])
    ax.set(xlim=(0,1), ylim=(-.6,8.7))
    ax.axis("off")
    ax.text(0, 8.08, "Candidate source · selector", size=9.4, color=SLATE, weight="bold")
    for x, label in ((.48, "Source opened"), (.76, "Supported answer")):
        ax.text(x, 8.08, label, size=9.4, color=SLATE, weight="bold")
    for i, (key, label) in enumerate(methods):
        y = 7.13-i
        counts = [grades[f"{q}-{key}/repaired"] for q in sample]
        before = sum(g["before"] for g in counts)
        assert r[key]["n"] == len(set(sample)) == 96 and before == r[key]["repaired"]["grounded"]
        supported = sum(g["after"] for g in counts)
        opened = r[key]["read_gold"]
        assert 0 <= supported <= opened <= 96
        ax.text(0,y,label,va="center",size=9.4)
        for x, count, color in ((.48,opened,BLUE),(.76,supported,TEAL)):
            ax.add_patch(Rectangle((x,y-.125),.135,.25,color="#e5ebee",lw=0))
            ax.add_patch(Rectangle((x,y-.125),.135*count/96,.25,color=color,lw=0))
            ax.text(x+.146,y,f"{count}/96",va="center",size=9.4)
    fig.text(.046,.199,"All arms used the same evidence-first writer and corrected automated grader.",
             color=SLATE,size=9.0)
    fig.text(.046,.181,"A pass requires a supported finding from a labeled paper and ≥75% plausible reads.",
             color=SLATE,size=9.0)


def ppo_panel(fig):
    results = read("online-results.json")
    ax = fig.add_axes([.574, .245, .372, .139])
    for arm, color, mark, label in [("wide-initial", BLUE, "o", "Starting policy"),
                                     ("wide-online", OCHRE, "s", "After sequential PPO")]:
        rates=np.array(results["source_found_by_read"][arm])/236*100
        ax.plot(range(1,9), rates, color=color, ls="--" if arm=="wide-initial" else "-",
                marker=mark, ms=4, lw=1.8, mfc="white" if arm=="wide-initial" else color, label=label)
    ax.set(xlim=(.85,8.15), ylim=(0,62), xticks=range(1,9), yticks=[0,20,40,60])
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.grid(axis="y", color=GRID, lw=.7)
    ax.set_axisbelow(True)
    ax.set_xlabel("Papers read", size=9.3, labelpad=3)
    ax.legend(loc="lower right", ncols=2, frameon=False, fontsize=8.9, handlelength=2)
    diff=results["test_effects"]["read_gold"]
    lo,hi=np.array(diff["ci95"])*100
    before,after=[results["test"][key]["read_gold"] for key in ("wide-initial","wide-online")]
    fig.text(.539,.199,f"A labeled source was opened on {before}/236 questions before training and {after}/236 after.",
             size=9.0,color=SLATE)
    fig.text(.539,.181,f"Paired difference  {diff['delta']*100:+.2f} points   ·   95% CI  [{lo:+.2f}, {hi:+.2f}]",
             size=9.0,color=INK,weight="bold")


def main():
    mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":9.6,"text.color":INK,
                         "axes.labelcolor":SLATE,"xtick.color":SLATE,"ytick.color":INK,
                         "axes.spines.top":False,"axes.spines.bottom":False,"axes.spines.left":False,
                         "axes.spines.right":False,"xtick.major.size":0,"ytick.major.size":0,
                         "pdf.fonttype":42,"axes.unicode_minus":True})
    graph = json.loads((ROOT/"data/processed_50k/dataset_info.json").read_text())["preprocessing_stats"]
    policies = read("quote-fix-results.json")["conditions"]
    reader=read("fulltext-results.json")["primary"]
    fig = plt.figure(figsize=(13.6,10.35),facecolor="white")
    fig.text(.045,.967,"Graph Research Agent results",size=28,weight="bold",va="top")
    fig.text(.046,.915,"Temporal citation prediction on OpenAlex and evidence-guided paper selection on held-out research questions",
             size=13,color=SLATE,va="top")
    rule(fig,.046,.880,.908)
    heading(fig,.046,.860,"A","Which citations will a new paper make?",
            f"OpenAlex · {graph['num_papers']:,} papers · {graph['num_edges']:,} citation edges · 2023–24 test")
    heading(fig,.539,.860,"B","Which papers rank first for a question?",
            "LitSearch · one search · 524 questions in 476 source groups")
    citation_panel(fig)
    static_panel(fig)
    rule(fig,.046,.485,.908)
    heading(fig,.046,.463,"C","What does the agent find in eight reads?",
            "LitSearch · the same 96 questions per method · up to eight reads")
    heading(fig,.539,.463,"D","Does sequential PPO improve source recovery?",
            "LitSearch · 236 paired questions · cumulative share opening a labeled paper")
    reading_panel(fig)
    ppo_panel(fig)
    rule(fig,.046,.159,.908)
    for x, title, value, line1, line2 in (
        (.046,"Supported answers in the primary agent test",
         f"{policies['wide-ppo/repaired']['corrected_grounded']}/240 vs. {policies['ranked/original']['corrected_grounded']}/240",
         "Wide PPO + evidence-first writer vs. ranked GraphSAGE + original writer.",
         "Both received the same eight-read budget and corrected grader."),
        (.539,"Answer quality when the correct paper is already open",
         f"{reader['right']*100:.2f} → {reader['left']*100:.2f} F1",
         "Abstract alone vs. abstract plus three question-ranked body passages.",
         f"QASPER · {reader['queries']:,} questions with human text answers · token F1 on a 0–100 scale."),
    ):
        fig.text(x,.141,title,fontsize=10.4,weight="bold",va="top")
        fig.text(x,.113,value,fontsize=19,weight="bold",color=TEAL,va="top")
        fig.text(x,.072,line1,fontsize=9,color=SLATE,va="top")
        fig.text(x,.051,line2,fontsize=9,color=SLATE,va="top")
    DEST.mkdir(parents=True,exist_ok=True)
    target=DEST/"graph-research-agent-results"
    fig.savefig(target.with_suffix(".png"),dpi=250,facecolor="white")
    fig.savefig(target.with_suffix(".pdf"),facecolor="white",
                metadata={"Title":"Graph Research Agent results",
                          "Subject":"OpenAlex citation benchmark and held-out research agent evaluations"})
    plt.close(fig)


if __name__ == "__main__":
    main()
