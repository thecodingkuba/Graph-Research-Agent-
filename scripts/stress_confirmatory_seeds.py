"""Repeat the fixed entire head-training schedule with independent initialization and minibatch seeds."""

import copy
import gzip
import json
import time

import numpy as np
import torch
from cache_confirmatory_slates import RUN, OUT, read, dump
from src.research.search_selector import SCHEMA, SearchSelector, from_bundle
from src.research.title_reranker import REVISION
from train_search_selector import load, metrics, supervised_step
from train_confirmatory import fit_seed


def train():
    torch.set_num_threads(3)
    old_train = load("train")
    old_val = load("val")
    train, val = [torch.load(RUN / (s + "-slates.pt"), weights_only=True) for s in ("train", "val")]
    out = OUT / "seed-stress-checkpoints"
    out.mkdir(exist_ok=True)
    history_path = OUT / "seed-stress-training.json"
    hist = read(history_path) if history_path.exists() else {}
    for seed in range(3, 15):
        if str(seed) in hist:
            continue
        start = time.time()
        torch.manual_seed(224 + seed)
        fresh = SearchSelector()
        optimizer = torch.optim.AdamW(fresh.parameters(), lr=0.001)
        x, y, _ = old_train
        best = -1
        epochs = []
        for epoch in range(1, 7):
            for ix in torch.randperm(len(x)).split(256):
                supervised_step(fresh, optimizer, x[ix].float(), y[ix])
            scores = metrics(fresh, old_val)
            epochs.append(scores)
            if scores["ndcg3"] > best:
                selected = epoch
                best = scores["ndcg3"]
                warm = copy.deepcopy(fresh.state_dict())
        bundle = dict(
            schema=SCHEMA,
            encoder_revision=REVISION,
            model=warm,
            seed=seed,
            retrieval_protocol="grounded-v7",
            pretraining_epoch=selected,
        )
        torch.manual_seed(224 + seed)
        actor = from_bundle(bundle, graph=True)
        rows = fit_seed(actor, bundle, train, val, seed, out)
        hist[str(seed)] = dict(
            pretraining=epochs,
            selected_pretraining_epoch=selected,
            adaptation=rows,
            seconds=time.time() - start,
        )
        dump(history_path, hist)
        print("completed independent seed", seed, "seconds", round(time.time() - start, 1), flush=True)


def score():
    feats = torch.load(RUN / "external-study-features.pt", weights_only=True)
    rows = read(OUT / "external-queries.json")
    groups = sorted({r["group"] for r in rows})
    q_to_g = {r["id"]: groups.index(r["group"]) for r in rows}
    gold = {r["id"]: set(r["gold"]) for r in rows}
    all_scores = []
    seeds = []
    by_query = {}
    for seed in range(15):
        ck = OUT / ("checkpoints" if seed < 3 else "seed-stress-checkpoints")
        arms = []
        for phase in ("supervised", "ppo"):
            b = torch.load(ck / f"{phase}-s{seed}.pt", weights_only=True)
            model = from_bundle(b)
            scores = np.zeros(len(groups))
            counts = np.zeros(len(groups))
            with torch.inference_mode():
                for row in rows:
                    uid = row["id"]
                    gi = q_to_g[uid]
                    if uid in feats:
                        x, ids = feats[uid]
                        order = model.scores(x)[0].argsort(descending=True, stable=True).tolist()
                        hit = int(any(ids[i] in gold[uid] for i in order[:8]))
                    else:
                        hit = 0
                    scores[gi] += hit
                    counts[gi] += 1
                    by_query.setdefault(uid, {})[f"{phase}-s{seed}"] = hit
            arms.append(scores / counts)
        delta = arms[1] - arms[0]
        all_scores.append(delta)
        seeds.append(
            dict(
                seed=seed,
                supervised=float(arms[0].mean()),
                ppo=float(arms[1].mean()),
                delta=float(delta.mean()),
            )
        )
    a = np.array(all_scores)
    rng = np.random.default_rng(247)
    draws = []
    for _ in range(200):
        iseed = rng.integers(15, size=(100, 15))
        igroup = rng.integers(len(groups), size=(100, len(groups)))
        draws.extend(a[iseed[:, :, None], igroup[:, None, :]].mean((1, 2)).tolist())
    dump(
        OUT / "seed-stress-results.json",
        dict(
            seeds=seeds,
            source_groups=len(groups),
            mean_difference=float(a.mean()),
            two_way_ci95=np.quantile(draws, [0.025, 0.975]).tolist(),
            seed_range=[float(a.mean(1).min()), float(a.mean(1).max())],
            per_seed_sd=float(a.mean(1).std(ddof=1)),
        ),
    )
    with gzip.open(OUT / "seed-stress-per-query.json.gz", "wt") as fp:
        json.dump(by_query, fp)


if __name__ == "__main__":
    import sys

    if "--score" in sys.argv:
        score()
    else:
        train()
