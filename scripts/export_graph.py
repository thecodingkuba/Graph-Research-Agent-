"""Export a cleaned view of the citation graph for drawing (see src/data/viz.py).

    python scripts/export_graph.py                                   # full clean graph -> figures/graph/
    python scripts/export_graph.py --top 400 --name top400           # 400 most-cited papers, 200 per group
    python scripts/export_graph.py --years 2022 2023 2024 --english --name recent

Writes <out>/<name>.graphml (Gephi, Cytoscape, yEd, networkx), <name>_nodes.csv,
<name>_edges.csv and <name>_report.json. The training graph is not modified.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data import graph, viz  # noqa: E402


def parse_args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data-dir", type=Path, default=ROOT / "data" / "processed_50k")
    p.add_argument("--out", type=Path, default=ROOT / "figures" / "graph")
    p.add_argument("--name", default="clean")
    p.add_argument("--years", type=int, nargs="+", default=None)
    p.add_argument("--groups", nargs="+", default=None, help="e.g. ml compbio")
    p.add_argument("--english", action="store_true", help="keep only language = en")
    p.add_argument("--top", type=int, default=None, help="keep the N most-cited papers (split across groups)")
    p.add_argument("--keep-duplicates", action="store_true", help="do not merge preprint/journal versions")
    p.add_argument("--keep-isolated", action="store_true", help="do not restrict to the largest component")
    p.add_argument("--label-len", type=int, default=60)
    return p.parse_args()


def main():
    args = parse_args()
    data, papers = graph.load_dataset(args.data_dir)
    nodes, edges, report = viz.clean_view(
        data, papers, years=args.years, groups=args.groups, merge_duplicates=not args.keep_duplicates,
        largest_component=not args.keep_isolated, languages=["en"] if args.english else None,
        label_len=args.label_len)
    if args.top:
        nodes, edges = viz.top_subgraph(nodes, edges, args.top)
        report.update({"top": args.top, "papers_out": len(nodes), "edges_out": len(edges),
                       "cross_edge_share": float(edges.cross.mean()) if len(edges) else 0.0})
    args.out.mkdir(parents=True, exist_ok=True)
    viz.export_graphml(nodes, edges, args.out / f"{args.name}.graphml")
    nodes.to_csv(args.out / f"{args.name}_nodes.csv", index=False)
    edges.to_csv(args.out / f"{args.name}_edges.csv", index=False)
    (args.out / f"{args.name}_report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    print(f"wrote {args.out}/{args.name}.graphml (+ _nodes.csv, _edges.csv, _report.json)")


if __name__ == "__main__":
    main()
