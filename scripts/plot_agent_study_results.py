"""Render the completed selector study and a separate, four-question graph-method snapshot."""

from collections import Counter
import hashlib
import json
from pathlib import Path
from statistics import mean
import shutil

import matplotlib

matplotlib.use("Agg")
from matplotlib import colors, pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

OUTPUT = Path(__file__).resolve().parents[1] / "agent_outputs"
STUDY = OUTPUT / "scaled-selector-20261209"
CURRENT = OUTPUT / "current"
SURFACES = OUTPUT / "overnight-20261209/revisions/grounded-v7_scoped-v2/all-methods"
SURFACE_DATA = CURRENT / "graph-surfaces-first-four.json"
METHODS = {
    "ranked": "Default GraphSAGE ranking",
    "prior": "Frozen MiniLM",
    "supervised": "Supervised MiniLM",
    "ppo": "PPO before graph training",
    "graph-u6": "PPO after graph training",
}
SHORT = ["Default\nranking", "Frozen\nMiniLM", "Supervised\nMiniLM", "PPO\nbefore", "PPO\nafter"]
QUESTIONS = [
    "Quantization · activation outliers",
    "Quantization · per-channel error",
    "Optical flow · motion boundaries",
    "Optical flow · occlusions",
    "Graph explanations · compact subgraphs",
    "Graph explanations · faithfulness",
    "Calibration · post-processing",
    "Calibration · sparsely populated bins",
    "Entity linking · ambiguous names",
    "Entity linking · rare candidates",
    "Search ranking · top-weighted losses",
    "Search ranking · click-position bias",
    "Odometry · loop closure",
    "Odometry · independently moving objects",
    "Pruning · channel selection",
    "Pruning · hardware latency",
    "Recommendation · new users",
    "Recommendation · item diversity",
    "Imputation · bidirectional context",
    "Imputation · irregular intervals",
]
SURFACE_GROUPS = {
    "Search controllers": {
        "text-fixed": "Fixed text search",
        "text": "Adaptive text search",
        "gnn-fixed": "Fixed text + GraphSAGE",
        "gnn": "Adaptive text + GraphSAGE",
        "walk": "Adaptive text + DeepWalk",
        "citation": "Adaptive text + citation links",
    },
    "Learned paper rankings": {
        "mlp-decoder": "MLP · citation score",
        "mlp-neighbors": "MLP · embedding similarity",
        "sage-decoder": "GraphSAGE · citation score",
        "sage-neighbors": "GraphSAGE · embedding similarity",
        "gat-decoder": "GAT · citation score",
        "gat-neighbors": "GAT · embedding similarity",
    },
    "Other paper rankings": {
        "deepwalk": "DeepWalk embeddings",
        "cosine": "SciBERT text similarity",
        "common": "Common neighbors",
        "adamic": "Adamic–Adar",
        "pagerank": "PageRank",
        "ppr": "Personalized PageRank",
        "degree": "Citation in-degree",
        "random": "Random",
    },
}
INK = "#192f40"
MUTED = "#496171"
GRID = "#d7e1e5"
TEAL = "#087970"
NAVY = "#35566c"
AMBER = "#a75b24"
FILL = colors.LinearSegmentedColormap.from_list("evidence", ["#f2f7f6", "#b1d8d2", "#448e87", "#075752"])
PASS_FILL = colors.LinearSegmentedColormap.from_list("pass", ["#f1f4f7", "#a9bfd4", "#52769a", "#233f60"])


def load(path):
    return json.loads(path.read_text())


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def read_counts(trace):
    steps = trace["steps"]
    counts = [len(s["evidence_ids"]) for s in steps]
    ids = [i for s in steps for i in s["evidence_ids"]]
    assert len(set(ids)) == len(ids) and set(ids) == {e["evidence_id"] for e in trace["evidence"]}
    return counts


def selector_runs():
    summary = load(STUDY / "graph-test.json") | load(STUDY / "graph-secondary-test.json")
    questions = load(STUDY / "agent-queries.json")
    assert len(questions) == len(QUESTIONS) and set(METHODS) == set(summary)
    records = []
    for arm in METHODS:
        split = "secondary-test" if arm == "ppo" else "test"
        rows = []
        for path in sorted((STUDY / split).glob(f"{arm}-s*/q*/assessment.json")):
            a = load(path)
            t = load(path.with_name("trace.json"))
            i, seed = a["index"], a["seed"]
            assert a["arm"] == arm and a["query"] == t["query"] == questions[i]["query"]
            assert a["family"] == questions[i]["family"] and seed == t["seed"]
            counts = read_counts(t)
            decisions = a["navigation"]["decisions"]
            n = len(counts)
            assert 0 < n <= 20 and len(decisions) == n and not a["integrity_errors"]
            plausible = sum(d["title"]["plausible"] for d in decisions)
            assert abs(plausible / n - a["plausible_read_fraction"]) < 1e-9
            assert a["has_direct_finding"] == bool(a["released_findings"])
            assert a["passed"] == (a["has_direct_finding"] and plausible / n >= 0.75)
            rows.append(
                dict(
                    arm=arm,
                    seed=seed,
                    question=i,
                    family=a["family"],
                    reads=n,
                    plausible_reads=plausible,
                    reads_adding_evidence=sum(v > 0 for v in counts),
                    excerpts_per_read=counts,
                    saved_excerpts=sum(counts),
                    draft_findings=a["raw_findings"],
                    released_findings=a["released_findings"],
                    direct=a["has_direct_finding"],
                    passed=a["passed"],
                    trace=str(path.with_name("trace.json").relative_to(STUDY)),
                    assessment=str(path.relative_to(STUDY)),
                )
            )
        assert {(r["question"], r["seed"]) for r in rows} == {
            (i, s) for i in range(20) for s in range(1 if arm in ("ranked", "prior") else 3)
        }
        assert len(rows) == summary[arm]["n"] and sum(r["passed"] for r in rows) == summary[arm]["passes"]
        assert sum(r["direct"] for r in rows) == summary[arm]["direct"]
        assert abs(mean(r["plausible_reads"] / r["reads"] for r in rows) - summary[arm]["navigation"]) < 1e-9
        records.extend(rows)
    assert len(records) == 220
    save(
        STUDY / "agent-results-detail.json",
        {
            "questions": questions,
            "methods": METHODS,
            "metrics": {
                "plausible_reads": "Frozen judge considered the picked title relevant or a plausible bridge.",
                "reads_adding_evidence": "Count of reads with at least one new bank excerpt. Rates pool actual reads.",
                "direct": "At least one source-verified finding was released by the automated assessor.",
                "passed": "direct and at least 75% plausible reads; source integrity checked.",
                "excerpts_per_read": "Number of newly saved bank excerpts at successive actual reads, starting at read one.",
            },
            "runs": records,
        },
    )
    return records


def surface_snapshot():
    if not (SURFACES / "completed-question-3.json").exists():
        return load(SURFACE_DATA)
    details = []
    for i in range(4):
        receipt = load(SURFACES / f"completed-question-{i}.json")[0]
        by_method = {r["arm"]: r for r in receipt}
        assert len(by_method) == 20 and set(by_method) == set().union(
            *(g.keys() for g in SURFACE_GROUPS.values())
        )
        for arm, r in by_method.items():
            path = SURFACES / f"q{i}-{arm}" / "trace.json"
            t = load(path)
            assert t["read_budget"] == 20 and len(t["steps"]) == r["reads"] and r["query_index"] == i
            counts = read_counts(t)
            details.append(
                dict(
                    question=i,
                    query=t["query"],
                    family=r["family"],
                    method=arm,
                    reads=len(counts),
                    reads_adding_evidence=sum(v > 0 for v in counts),
                    saved_excerpts=sum(counts),
                    excerpts_per_read=counts,
                    picked_papers=[s["picked"] for s in t["steps"]],
                    trace_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                )
            )
    data = {
        "scope": "First four complete questions only, from a separate twenty-question overnight experiment.",
        "metric": "Reads adding at least one bank excerpt divided by actual abstracts read.",
        "methods": SURFACE_GROUPS,
        "runs": details,
    }
    save(SURFACE_DATA, data)
    return data


def page(width, height):
    return plt.figure(figsize=(width, height), facecolor="white")


def txt(fig, x, y, s, size=11, bold=False, color=INK, align="left"):
    return fig.text(
        x, y, s, ha=align, va="center", fontsize=size, color=color, fontweight="bold" if bold else "normal"
    )


def rule(fig, x1, x2, y):
    fig.add_artist(Line2D([x1, x2], [y, y], transform=fig.transFigure, color=GRID, linewidth=0.8))


def crop_text(value):
    return "white" if colors.rgb_to_hsv(colors.to_rgb(value))[2] < 0.65 else INK


def matrix_cell(fig, left, y, width, height, value, text, palette, size=10):
    color = palette(value)
    fig.add_artist(
        Rectangle(
            (left, y - height / 2),
            width,
            height,
            transform=fig.transFigure,
            facecolor=color,
            edgecolor="white",
            linewidth=0.65,
        )
    )
    txt(fig, left + width / 2, y, text, size, color=crop_text(color), align="center")


def save_figure(fig, name, study=True):
    path = (STUDY if study else CURRENT) / name
    fig.savefig(path, dpi=155, facecolor="white")
    plt.close(fig)
    if study:
        shutil.copyfile(path, CURRENT / name)


def overview(records):
    fig = page(12, 8.05)
    txt(fig, 0.045, 0.941, "Paper choices and answer quality by selector", 23, True)
    txt(
        fig,
        0.045,
        0.886,
        "20 held-out questions  ·  10 topic families  ·  220 runs on the same 50,000-paper graph",
        11.5,
        color=MUTED,
    )
    rule(fig, 0.045, 0.955, 0.846)
    col = [0.345, 0.49, 0.625, 0.755, 0.884]
    txt(fig, 0.045, 0.792, "Paper selector", 11, True)
    for x, s in zip(
        col,
        [
            "Plausible\nreads",
            "Reads adding\nevidence",
            "Runs with a\ndirect finding",
            "Runs\npassing",
            "Passes / runs\nby seed",
        ],
        strict=True,
    ):
        txt(fig, x, 0.793, s, 10.5, True, align="center")
    for i, (arm, name) in enumerate(METHODS.items()):
        rows = [r for r in records if r["arm"] == arm]
        y = 0.721 - i * 0.061
        txt(fig, 0.045, y, name, 11.25, arm == "graph-u6")
        n = len(rows)
        metrics = [
            mean(r["plausible_reads"] / r["reads"] for r in rows),
            sum(r["reads_adding_evidence"] for r in rows) / sum(r["reads"] for r in rows),
            sum(r["direct"] for r in rows) / n,
            sum(r["passed"] for r in rows) / n,
        ]
        for j, val in enumerate(metrics):
            matrix_cell(
                fig, col[j] - 0.061, y, 0.122, 0.046, val, f"{val:.1%}", FILL if j < 2 else PASS_FILL, 11
            )
        counts = [sum(r["passed"] for r in rows if r["seed"] == s) for s in sorted({r["seed"] for r in rows})]
        txt(fig, col[-1], y, " · ".join(f"{c}/20" for c in counts), 9.25, align="center")
    txt(
        fig,
        0.045,
        0.417,
        "Plausibility is averaged across runs. Evidence yield counts actual reads that added an excerpt.",
        10,
        color=MUTED,
    )
    txt(
        fig,
        0.045,
        0.387,
        "A pass requires a source-verified finding judged direct and at least 75% plausible reads.",
        10,
        color=MUTED,
    )
    rule(fig, 0.045, 0.955, 0.347)
    txt(fig, 0.045, 0.306, "How directly did the first finding answer the question?", 15, True)
    txt(
        fig,
        0.045,
        0.268,
        "Masked review by one AI reviewer  ·  10 questions per selector  ·  Published finding, or first draft if withheld",
        10,
        color=MUTED,
    )
    cases = load(STUDY / "review/review.json")["cases"]
    levels = [
        ("direct", "Direct", "#126d66"),
        ("partial", "Partial", "#92c7bd"),
        ("background", "Background", "#c8d2dc"),
        ("off-topic", "Off-topic", "#b16a43"),
    ]
    xbase = 0.316
    barw = 0.425
    for i, (arm, name) in enumerate((a, b) for a, b in METHODS.items() if a != "ppo"):
        grades = Counter(r["grade"] for r in cases if r["arm"] == arm)
        assert sum(grades.values()) == 10 and set(grades) <= set(l[0] for l in levels)
        y = 0.218 - 0.045 * i
        x = xbase
        txt(fig, 0.045, y, name, 10.25)
        for k, label, color in levels:
            count = grades[k]
            w = count * barw / 10
            if count:
                fig.add_artist(
                    Rectangle(
                        (x, y - 0.016), w, 0.032, transform=fig.transFigure, fc=color, ec="white", lw=0.65
                    )
                )
                txt(
                    fig,
                    x + w / 2,
                    y,
                    str(count),
                    9,
                    True,
                    "white" if k in ("direct", "off-topic") else INK,
                    align="center",
                )
            x += w
        _, label, color = levels[i]
        fig.add_artist(
            Rectangle((0.785, y - 0.0065), 0.011, 0.013, transform=fig.transFigure, fc=color, ec="none")
        )
        txt(fig, 0.805, y, label, 10)
    txt(
        fig,
        0.045,
        0.031,
        "The review covers first findings only. The search-only PPO checkpoint was outside the masked sample.",
        9,
        color=MUTED,
    )
    save_figure(fig, "final-agent-results.png")


def questions_figure(records):
    fig = page(13, 10.4)
    txt(fig, 0.039, 0.949, "What happened on each research question?", 23, True)
    txt(
        fig,
        0.039,
        0.905,
        "Each row shows the same question across five selectors. The two panels measure different parts of the run.",
        11.5,
        color=MUTED,
    )
    rule(fig, 0.039, 0.965, 0.869)
    left1, left2, w = 0.322, 0.658, 0.0595
    txt(fig, left1, 0.836, "Reads adding evidence", 14, True, TEAL)
    txt(fig, left2, 0.836, "Runs passing / runs attempted", 14, True, NAVY)
    txt(fig, 0.039, 0.78, "Research question", 10.5, True)
    for j, label in enumerate(SHORT):
        for start in (left1, left2):
            txt(fig, start + (j + 0.5) * w, 0.781, label, 9.25, True, align="center")
    for i, label in enumerate(QUESTIONS):
        y = 0.732 - 0.0317 * i
        if i % 2 == 0:
            rule(fig, 0.039, 0.958, y + 0.0167)
        txt(fig, 0.039, y, label, 9.15)
        for j, arm in enumerate(METHODS):
            rows = [r for r in records if r["arm"] == arm and r["question"] == i]
            n = len(rows)
            rate = sum(r["reads_adding_evidence"] for r in rows) / sum(r["reads"] for r in rows)
            p = sum(r["passed"] for r in rows)
            matrix_cell(fig, left1 + j * w, y, w, 0.0298, rate, f"{rate:.0%}", FILL, 9.4)
            matrix_cell(fig, left2 + j * w, y, w, 0.0298, p / n, f"{p}/{n}", PASS_FILL, 9.4)
    rule(fig, 0.039, 0.959, 0.096)
    txt(
        fig,
        0.039,
        0.062,
        "Evidence yield pools actual reads across seeds. Pass counts use the same automated end-to-end test for every question.",
        10,
        color=MUTED,
    )
    txt(
        fig,
        0.039,
        0.034,
        "The default and frozen selectors ran once per question. The supervised and both PPO selectors ran three seeds per question.",
        9.5,
        color=MUTED,
    )
    save_figure(fig, "agent-results-by-question.png")


def surface_figure(data):
    fig = page(11, 9.8)
    txt(fig, 0.048, 0.947, "Evidence collection across graph methods", 22, True)
    txt(
        fig,
        0.048,
        0.903,
        "Interim results  ·  First 4 of 20 overnight questions  ·  80 runs  ·  Separate from the completed selector study",
        11,
        color=AMBER,
    )
    rule(fig, 0.048, 0.947, 0.865)
    labels = [
        "Deformable\nalignment",
        "Registration\nobjective",
        "Multiscale\ncommunities",
        "Partition\nparameters",
        "All four\nquestions",
    ]
    txt(fig, 0.048, 0.808, "Method", 10.7, True)
    left = 0.403
    w = 0.105
    for j, label in enumerate(labels):
        txt(fig, left + (j + 0.5) * w, 0.808, label, 10.2, True, align="center")
    y = 0.752
    for group, methods in SURFACE_GROUPS.items():
        txt(fig, 0.048, y, group, 11.5, True, NAVY)
        rule(fig, 0.401, 0.929, y)
        y -= 0.0302
        for arm, name in methods.items():
            rows = sorted((r for r in data["runs"] if r["method"] == arm), key=lambda r: r["question"])
            assert [r["question"] for r in rows] == list(range(4))
            txt(fig, 0.048, y, name, 10.25)
            for j, rs in enumerate([[r] for r in rows] + [rows]):
                k = sum(r["reads_adding_evidence"] for r in rs)
                n = sum(r["reads"] for r in rs)
                value = k / n if n else 0
                matrix_cell(
                    fig,
                    left + j * w,
                    y,
                    w,
                    0.0249,
                    value,
                    f"{k}/{n}" if j < 4 else (f"{value:.1%}" if n else "—"),
                    FILL,
                    10,
                )
            y -= 0.0271
        y -= 0.012
    rule(fig, 0.048, 0.942, 0.080)
    txt(
        fig,
        0.048,
        0.048,
        "Cells show reads adding an excerpt / actual reads. The last column pools reads over these four questions.",
        9.8,
        color=MUTED,
    )
    txt(
        fig,
        0.048,
        0.021,
        "Saved excerpts measure evidence collection. Final answer-quality grades for this comparison are pending.",
        9.8,
        color=MUTED,
    )
    save_figure(fig, "graph-surfaces-first-four.png", study=False)


if __name__ == "__main__":
    CURRENT.mkdir(exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans"})
    runs = selector_runs()
    overview(runs)
    questions_figure(runs)
    surface_figure(surface_snapshot())
