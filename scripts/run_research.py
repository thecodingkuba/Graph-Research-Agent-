"""Run the research agent using a single query; optional flags support reproducible experiments."""

import argparse
import sys
import shutil
import os
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import torch
from src.research.language import LanguageModel, local_endpoint
from src.research.policy import Selector
from src.research.retrieval import Corpus, CONTROLLERS, RANKERS
from src.research.session import run_session, save_json, render
from src.research.quality import review_and_retry
from src.research.publication import qualify_brief, render_scope


def corpus_args(parser):
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data/processed_50k")
    parser.add_argument("--checkpoint", type=Path)
    parser.add_argument("--walk-index", type=Path)
    parser.add_argument("--cutoff", type=int)


def load_corpus(args, method):
    path = args.checkpoint
    if path is None and (method.startswith("gnn") or method.startswith(("sage-", "gat-", "mlp-"))):
        run = "mlp_deg_s0" if method.startswith("mlp-") else "sage_deg_knn100_s0"
        if method.startswith("gat-"):
            run = "s8k_gat_deg"
        path = ROOT / "runs" / run
    corpus = Corpus(args.data_dir, checkpoint=path, walk_file=args.walk_index, cutoff=args.cutoff)
    if method.startswith("gnn") and corpus.kind != "sage":
        raise ValueError("The GNN controller requires a GraphSAGE checkpoint")
    return corpus


def load_selector(path, corpus=None, embedding_vectors=None):
    bundle = torch.load(path, map_location="cpu", weights_only=True)
    from src.research.embedding_policy import EmbeddingRankSelector, selector_from_bundle
    if bundle.get("schema") == EmbeddingRankSelector.schema:
        if corpus is None or embedding_vectors is None:
            raise ValueError("Embedding-rank PPO loading requires a corpus and --embedding-vectors")
        return selector_from_bundle(bundle, corpus, embedding_vectors)
    from src.research.search_selector import SCHEMA, from_bundle

    if bundle["schema"] == SCHEMA:
        return from_bundle(bundle)
    from src.research.policy import PaperGraphSelector
    if bundle["schema"] == PaperGraphSelector.schema:
        model = PaperGraphSelector(bundle["graph_dim"]).eval()
        model.load_state_dict(bundle["model"])
        return model
    if bundle["schema"] != "paper-selector-v1":
        raise ValueError("Unrecognized PPO checkpoint")
    model = Selector().eval()
    model.load_state_dict(bundle["model"])
    return model


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("query")
    p.add_argument(
        "--retrieval",
        choices=(
            "dense-v1",
            "hybrid-v2",
            "screened-v3",
            "focused-v4",
            "concept-v5",
            "topic-v6",
            "grounded-v7",
        ),
    )
    p.add_argument("--method", choices=CONTROLLERS + RANKERS, default="gnn")
    p.add_argument(
        "--embedding-vectors", type=Path,
        default=ROOT / "runs/embedding-context-vectors",
        help="aligned vector tables for an embedding-rank PPO checkpoint",
    )
    selection = p.add_mutually_exclusive_group()
    selection.add_argument("--policy", type=Path, help="trained PPO checkpoint")
    selection.add_argument("--ranked", action="store_true", help="use the first screened paper as a baseline")
    p.add_argument(
        "--title-reranker", type=Path, help="experimental title reranking and source-qualified findings"
    )
    p.add_argument("--reads", type=int, default=10)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--fixed-budget", action="store_true")
    p.add_argument("--out", type=Path)
    corpus_args(p)
    args = p.parse_args()
    if args.method == "gnn" and not args.ranked and args.policy is None:
        args.policy = ROOT / "checkpoints" / "paper-graph-selector.pt"
    if args.retrieval:
        os.environ["RESEARCH_RETRIEVAL"] = args.retrieval
    elif args.policy and "RESEARCH_RETRIEVAL" not in os.environ:
        meta = torch.load(args.policy, map_location="cpu", weights_only=True)
        os.environ["RESEARCH_RETRIEVAL"] = meta.get("retrieval_protocol", "dense-v1")
    os.environ.setdefault("RESEARCH_RETRIEVAL", "grounded-v7")
    args.retrieval = os.environ["RESEARCH_RETRIEVAL"]
    torch.set_num_threads(4)
    corpus = load_corpus(args, args.method)
    if args.title_reranker:
        if args.method not in ("gnn", "text", "citation", "walk") or args.retrieval != "grounded-v7":
            p.error("Title reranking requires a grounded-v7 adaptive controller")
        from src.research.title_reranker import RerankedCorpus, load_reranker

        corpus = RerankedCorpus(corpus, load_reranker(args.title_reranker))
    policy = load_selector(args.policy, corpus, args.embedding_vectors) if args.policy else None
    if policy is not None:
        from src.research.search_selector import SearchCorpus, SearchSelector, load_search_encoder

        if isinstance(policy, SearchSelector):
            if args.method != "gnn" or args.retrieval != "grounded-v7":
                p.error("The scientific-search selector requires grounded-v7 GraphSAGE retrieval")
            encoder_path = args.title_reranker or Path.home() / ".cache/graph-research-agent/title-reranker"
            corpus = SearchCorpus(corpus, load_search_encoder(encoder_path))
    out = args.out or ROOT / "agent_outputs/research_runs" / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    out.mkdir(parents=True, exist_ok=False)
    save_json(out / "config.json", {k: str(v) if isinstance(v, Path) else v for k, v in vars(args).items()})
    checked = corpus.protocol in (
        "screened-v3",
        "focused-v4",
        "concept-v5",
        "topic-v6",
        "grounded-v7",
    ) and args.method in (
        "gnn",
        "text",
        "citation",
        "walk",
    )
    first = out / "original" if checked else out
    first.mkdir(exist_ok=True)
    with local_endpoint() as endpoint:
        llm = LanguageModel(endpoint, cache_dir=out / "llm-cache" if checked else None)
        state, _ = run_session(
            corpus,
            llm,
            args.query,
            args.method,
            args.reads,
            policy=policy,
            fixed_budget=args.fixed_budget,
            seed=args.seed,
            output=first,
        )
        if args.title_reranker or (policy is not None and isinstance(policy, SearchSelector)):
            from src.research.title_reranker import load_reranker
            encoder_path = args.title_reranker or Path.home() / ".cache/graph-research-agent/title-reranker"
            from scripts.review_read_abstracts import passage_queue
            from src.research.answerability import load_answerability
            from src.research.trajectory_assessment import assess

            report = assess(
                state, corpus, llm, load_answerability(encoder_path.parent / "answerability")
            )
            save_json(out / "assessment.json", report)
            state = {
                **state,
                "answer": report["released_answer"],
                "quality_status": "passed" if report["passed"] else "review required",
            }
            state["source_review_status"] = "independent review pending"
            save_json(out / "trace.json", state)
            papers = corpus.papers.set_index("openalex_id", verify_integrity=True)
            queue = passage_queue(state, papers, load_reranker(encoder_path))
            save_json(out / "passages-for-review.json", queue)
            brief = render(args.query, state["answer"], state["evidence"])
            title, _, body = brief.partition("\n")
            status = (
                "Automated research draft. Check the cited passage against the question before using a finding. "
                "[Review passages from the papers this agent opened](passages-for-review.json)."
            )
            (out / "brief.md").write_text(f"{title}\n\n{status}\n{body}")
        elif checked:
            result = review_and_retry(state, corpus, llm, out / "review", policy)
            selected = result["selected"]
            if selected:
                source = first if selected == "original" else out / "review" / selected
                if corpus.protocol == "grounded-v7":
                    import json

                    reviewed = qualify_brief(json.loads((source / "trace.json").read_text()), llm)
                    reviewed["quality_status"] = "passed"
                    save_json(out / "trace.json", reviewed)
                    brief = render(args.query, reviewed["answer"], reviewed["evidence"])
                    (out / "brief.md").write_text(brief + render_scope(reviewed["question_coverage"]))
                else:
                    for filename in ("trace.json", "brief.md"):
                        shutil.copyfile(source / filename, out / filename)
            else:
                state["answer"] = {
                    "findings": [],
                    "hypotheses": [],
                    "limitations": [
                        "The reviewed reading attempts did not establish a sufficiently supported answer. See review/review.json for the issues and original/ for the first attempt."
                    ],
                }
                state["quality_status"] = "needs diagnosis"
                save_json(out / "trace.json", state)
                (out / "brief.md").write_text(render(args.query, state["answer"], []))
    print(out / "brief.md")


if __name__ == "__main__":
    main()
