"""Blind replication of straightforward lexical retrieval and a protected lexical/graph ranking."""

from collections import Counter, defaultdict
import gzip
import hashlib
import json

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import torch

from build_search_training import DATA, COLUMNS, key
from cache_confirmatory_slates import ROOT, OUT, RUN, SCIBERT, MINILM, FixedEncoder, dump, read
from confirmatory_statistics import compare, holm
from prepare_confirmatory_queries import EXCLUDE, norm
from src.data.embeddings import SciBertEncoder
from src.research.retrieval import Corpus
from src.research.search_selector import SearchEncoder, SearchCorpus, from_bundle


SPEC = dict(
    motivation="The original locked LitSearch diagnostic favored BM25. This is a new prospective replication using previously unused search-log queries from the upstream SciRepEval validation and evaluation partitions. LitSearch results motivated this follow-up and do not serve as its test set.",
    sources="Native 50k graph and 64,183-paper LitSearch graph. Exclude previously scored or fitted query keys, all published train/validation/test candidate titles from scientific-search pretraining, any labeled sources in earlier graph or LitSearch manifests, and near-title copies. Only use identifiable clicked papers in the indicated corpus; interpret the endpoint as click recovery. Every retained query and gold title appears in at most one replication row, across both corpora.",
    sample="All safe 3-50 distinct-word queries with at least one novel uniquely title-linked clicked paper with a readable abstract on either graph; prefer external when both available. Resolve duplicate queries/target sets by fixed SHA priority. No optional stopping.",
    methods="BM25 standalone, frozen fused GraphSAGE, each wide PPO seed on the fused slate, and a fixed alternating merge that reserves ranks 1,3,5,7 for the next unseen BM25 paper and ranks 2,4,6,8 for the next unseen graph PPO paper (fall back to the other stream on exhaustion). The same two streams continue to depth 50. No weight fitting. Identical readable corpus and original query for all methods.",
    inference="Hit@8 equally weighted queries, average seeds within question. Three paired two-sided contrasts per corpus: BM25 minus wide PPO, lexical reserve minus wide PPO, and lexical reserve minus BM25. Report all six, Holm adjusted across them; simultaneous 99.167% intervals from 20k paired bootstraps, plus unadjusted 95%. Also report full Hit@1,5,8,20 and reciprocal rank. This is a separate replication family from the original three primary tests.",
)


def alternate(a, b, limit=50):
    pos = [0, 0]
    streams = [a, b]
    chosen = []
    seen = set()
    for j in range(limit):
        for side in [j % 2, 1 - j % 2]:
            stream = streams[side]
            while pos[side] < len(stream) and stream[pos[side]] in seen:
                pos[side] += 1
            if pos[side] < len(stream):
                item = stream[pos[side]]
                pos[side] += 1
                chosen.append(item)
                seen.add(item)
                break
        else:
            break
    return chosen


def freeze():
    path = OUT / "replication-protocol.json"
    if path.exists() and read(path) != SPEC:
        raise ValueError("Changed follow-up protocol")
    dump(path, SPEC)
    papers = {
        label: pd.read_parquet(folder / "papers.parquet", columns=["openalex_id", "title", "abstract"])
        for label, folder in [("external", RUN / "litsearch"), ("native", ROOT / "data/processed_50k")]
    }
    full = read(OUT / "native-source-queries.json") + read(OUT / "external-queries.json")
    known = {norm(r["query"]) for r in full}
    blocked_ids = {g for r in full for g in r["gold"]}
    graph = read(ROOT / "agent_outputs/scaled-selector-20261209/graph-train.json")
    known.update(norm(r["query"]) for r in graph)
    blocked_ids.update(g for r in graph for g in r["positive_papers"])
    for path in [
        ROOT / "agent_outputs/scaled-selector-20261209/agent-queries.json",
        ROOT / "data_examples/research_overnight_20261209.json",
    ]:
        known.update(norm(r["query"]) for r in read(path))
    blocked = set()
    from prepare_litsearch_study import CACHE

    upstream = pd.read_parquet(CACHE / "query.parquet")
    known.update(norm(q) for q in upstream["query"])
    blocked_ids.update("S2:" + str(g) for gr in upstream.corpusids for g in gr)
    for split in ("train", "val", "test"):
        for line in (ROOT / f"runs/scaled_search_20261209/{split}.jsonl").open():
            r = json.loads(line)
            known.add(norm(r["query"]))
            blocked.update(key(d["title"]) for d in r["documents"])
    for tab in papers.values():
        blocked.update(key(t) for t in tab[tab.openalex_id.isin(blocked_ids)].title.dropna())
    names = {}
    for label, tab in papers.items():
        matches = defaultdict(list)
        for r in tab.itertuples():
            t = key(r.title) if isinstance(r.title, str) else ""
            if (
                t
                and isinstance(r.abstract, str)
                and r.abstract.strip()
                and t not in blocked
                and not EXCLUDE.search(t)
            ):
                matches[t].append(r.openalex_id)
        names[label] = {t: ids[0] for t, ids in matches.items() if len(ids) == 1}
    candidates = []
    for prefix in ("evaluation", "validation"):
        for path in sorted(DATA.glob(prefix + "-*.parquet")):
            for batch in pq.ParquetFile(path).iter_batches(512, columns=COLUMNS):
                for r in batch.to_pylist():
                    q = r["query"].strip()
                    k = norm(q)
                    ws = set(k.split())
                    if k in known or not 3 <= len(ws) <= 50 or EXCLUDE.search(q):
                        continue
                    gold = {key(d["title"]) for d in r["candidates"] if d["title"] and d["score"] > 0}
                    if gold & blocked or any(
                        len(ws & set(g.split())) / len(ws | set(g.split())) >= 0.7 for g in gold
                    ):
                        continue
                    for label in ("external", "native"):
                        usable = sorted(gold & names[label].keys())
                        if usable:
                            candidates.append(
                                (
                                    hashlib.sha256(("replicate|" + k).encode()).hexdigest(),
                                    k,
                                    q,
                                    label,
                                    usable,
                                    prefix,
                                )
                            )
                            break
    rows = []
    seen = set()
    used = set()
    for _, k, q, label, gold, split in sorted(candidates):
        if k in seen or used & set(gold):
            continue
        rows.append(
            dict(
                id="R" + str(len(rows)),
                query=q,
                corpus=label,
                gold=[names[label][t] for t in gold],
                upstream=split,
            )
        )
        seen.add(k)
        used.update(gold)
    dump(OUT / "replication-manifest.json", rows)
    print(dict(Counter(r["corpus"] for r in rows)), flush=True)


def main():
    import os, sys

    if sys.argv[1:] == ["freeze"]:
        return freeze()
    from score_confirmatory import retrieval_measures
    from confirmatory_statistics import bootstrap

    torch.set_num_threads(2)
    os.environ["RESEARCH_RETRIEVAL"] = "grounded-v7"
    rows = read(OUT / "replication-manifest.json")
    q = [r["query"] for r in rows]
    scibert = SciBertEncoder(str(SCIBERT), device="mps")
    encoded = np.concatenate([scibert.encode(q[i : i + 32]) for i in range(0, len(q), 32)])
    encoder = FixedEncoder(q, encoded)
    paired = SearchEncoder(MINILM, "mps")
    policies = [
        from_bundle(torch.load(OUT / f"checkpoints/ppo-s{s}.pt", weights_only=True)) for s in range(3)
    ]
    contrasts = {}
    summary = {}
    per = {}
    for label, dir in [("external", RUN / "litsearch"), ("native", ROOT / "data/processed_50k")]:
        base = Corpus(dir, encoder=encoder, cutoff=2024)
        base._load_model(ROOT / "runs/sage_deg_knn100_s0", inductive=label == "external")
        methods = defaultdict(dict)
        for row in (r for r in rows if r["corpus"] == label):
            q = row["query"]
            uid = row["id"]
            gold = set(row["gold"])
            rng = np.random.default_rng(224)
            slate = base.shortlist(q, q, base.anchors_for(q), set(), "gnn", rng)
            fused = [base.ids[n] for n in slate.nodes]
            bm25 = [base.ids[n] for n in base.lexical.search(q, 50)]
            preds = {"bm25": bm25, "fused": fused}
            feats = SearchCorpus(base, paired).features(q, q, slate, set(), 1.0) if fused else None
            with torch.inference_mode():
                for s, model in enumerate(policies):
                    order = (
                        model.scores(feats)[0].argsort(descending=True, stable=True).tolist()
                        if fused
                        else []
                    )
                    ranked = [fused[i] for i in order]
                    preds[f"ppo-s{s}"] = ranked
                    preds[f"reserve-s{s}"] = alternate(bm25, ranked)
            per[uid] = preds
            vals = {k: retrieval_measures(v, gold) for k, v in preds.items()}
            for phase in ("ppo", "reserve"):
                vals[phase] = {
                    m: float(np.mean([vals[f"{phase}-s{s}"][m] for s in range(3)])) for m in vals["bm25"]
                }
            for k, v in vals.items():
                methods[k][uid] = v
        n = len(methods["bm25"])
        summary[label] = {"n": n, "methods": {}}
        if n < 2:
            continue
        for k, rs in methods.items():
            summary[label]["methods"][k] = {
                m: float(np.mean([r[m] for r in rs.values()])) for m in next(iter(rs.values()))
            }
        group = {q: q for q in methods["bm25"]}
        for a, b in [("bm25", "ppo"), ("reserve", "ppo"), ("reserve", "bm25")]:
            x = {q: r["hit8"] for q, r in methods[a].items()}
            y = {q: r["hit8"] for q, r in methods[b].items()}
            d = compare(x, y, group)
            ds = bootstrap([x[q] - y[q] for q in x])
            d["simultaneous_ci"] = np.quantile(ds, [0.05 / 12, 1 - 0.05 / 12]).tolist()
            contrasts[label + " " + a + " minus " + b] = d
        print(label, n, flush=True)
    assert len(contrasts) == 6
    holm(contrasts)
    dump(OUT / "replication-results.json", dict(corpora=summary, contrasts=contrasts))
    with gzip.open(OUT / "replication-predictions.json.gz", "wt") as f:
        json.dump(per, f)


if __name__ == "__main__":
    main()
