"""Listwise warm start and on-policy PPO on judged scientific paper-search results."""

import copy
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import sys

import torch
from torch.distributions import Categorical

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.research.search_selector import SCHEMA, SearchSelector, query_hash
from src.research.title_reranker import REVISION
from src.research.session import save_json

RUN = ROOT / "runs/scaled_search_20261209"
REPORT = ROOT / "agent_outputs/scaled-selector-20261209"
DISCOUNT = torch.tensor([1.0, 1 / 1.584962500721156, 0.5])


def load(split):
    info = json.loads((RUN / "manifest.json").read_text())["splits"][split]
    f = RUN / f"{split}.jsonl"
    assert hashlib.sha256(f.read_bytes()).hexdigest() == info["sha256"]
    rows = [json.loads(l) for l in f.read_text().splitlines()]
    folder = RUN / "features" / info["sha256"]
    x = torch.cat([torch.load(folder / f"{i:06d}.pt", weights_only=True) for i in range(0, len(rows), 256)])
    y = torch.tensor([[d["score"] for d in r["documents"]] for r in rows], dtype=torch.float)
    assert x.shape == (len(rows), 10, 390) and torch.isfinite(x).all()
    return x, 2.0 ** y.clamp(0, 3) - 1, rows


def dcg(gains):
    return (gains[:, :3] * DISCOUNT).sum(1)


@torch.no_grad()
def metrics(model, data, individual=False):
    x, y, _ = data
    score = torch.cat([model.scores(b.float())[0] for b in x.split(512)])
    ordered = y.gather(1, score.argsort(dim=1, descending=True, stable=True))
    ideal = dcg(y.sort(dim=1, descending=True).values)
    ndcg = dcg(ordered) / ideal
    hit = (ordered[:, 0] > 0).float()
    if individual:
        return ndcg, hit
    return dict(ndcg3=ndcg.mean().item(), hit1=hit.mean().item())


def supervised_step(model, opt, x, g):
    logits, _ = model.scores(x)
    loss = -(g / g.sum(1, keepdim=True) * logits.log_softmax(-1)).sum(-1).mean()
    opt.zero_grad()
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1)
    opt.step()


def distribution_and_value(actor, features, mask):
    logits, values = actor.scores(features)
    dist = Categorical(logits=logits.masked_fill(mask, -1e8))
    value = values.masked_fill(mask, 0).sum(1) / (~mask).sum(1)
    return dist, value


def ppo_batch(actor, reference, opt, x, g):
    n = len(x)
    masks = []
    actions = []
    logps = []
    values = []
    rewards = []
    refs = []
    with torch.no_grad():
        mask = torch.zeros_like(g, dtype=torch.bool)
        ideal = dcg(g.sort(1, descending=True).values)
        for t in range(3):
            dist, v = distribution_and_value(actor, x, mask)
            ref, _ = distribution_and_value(reference, x, mask)
            a = dist.sample()
            masks.append(mask)
            actions.append(a)
            logps.append(dist.log_prob(a))
            values.append(v)
            refs.append(ref.probs)
            rewards.append(DISCOUNT[t] * g.gather(1, a[:, None]).squeeze(1) / ideal)
            mask = mask.scatter(1, a[:, None], True)
        returns = torch.stack(rewards).flip([0]).cumsum(0).flip([0]).reshape(-1)
        advantage = returns - torch.cat(values)
        advantage = (advantage - advantage.mean()) / advantage.std(unbiased=False).clamp_min(1e-6)
        masks, actions, logps, refs = map(torch.cat, (masks, actions, logps, refs))
    for _ in range(2):
        for idx in torch.randperm(n * 3).split(256):
            dist, value = distribution_and_value(actor, x[idx % n], masks[idx])
            ratio = (dist.log_prob(actions[idx]) - logps[idx]).exp()
            objective = torch.minimum(ratio * advantage[idx], ratio.clamp(0.8, 1.2) * advantage[idx])
            kl = (dist.probs * (dist.logits - refs[idx].clamp_min(1e-30).log())).sum(1)
            loss = (
                -objective.mean()
                + 0.5 * (value - returns[idx]).square().mean()
                + 0.06 * kl.mean()
                - 0.005 * dist.entropy().mean()
            )
            opt.zero_grad()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(actor.parameters(), 0.5)
            opt.step()
    return float(sum(r.mean() for r in rewards))


@lru_cache(maxsize=1)
def reserved_queries():
    hashes = set()
    for split in ("train","val"):
        with (RUN / f"{split}.jsonl").open() as f:
            hashes.update(query_hash(json.loads(line)["query"]) for line in f)
    graph = json.loads((REPORT/"graph-train.json").read_text())
    val = [r for r in json.loads((ROOT/"data_examples/research_overnight_20261209.json").read_text()) if r["split"]=="val"]
    # All stages reserve the entire downstream development pool to keep evaluation comparable.
    return {"training_query_hashes": "\n".join(sorted(hashes)), "training_queries": [r["query"] for r in graph+val],
            "families": sorted({r["topic"] for r in graph} | {r["family"] for r in val})}


def checkpoint(model, seed, phase, epoch):
    bundle = {
        **reserved_queries(),
        "schema": SCHEMA,
        "encoder_revision": REVISION,
        "retrieval_protocol": "grounded-v7",
        "model": model.state_dict(),
        "seed": seed,
        "phase": phase,
        "epoch": epoch,
    }
    path = REPORT / "checkpoints" / f"{phase}-s{seed}.pt"
    torch.save(bundle, path)
    return path


def main():
    torch.set_num_threads(3)
    (REPORT / "checkpoints").mkdir(parents=True, exist_ok=True)
    train = load("train")
    val = load("val")
    x, g, _ = train
    history = {}
    checkpoint(SearchSelector(), 0, "prior", 0)
    for seed in range(3):
        torch.manual_seed(224 + seed)
        actor = SearchSelector()
        opt = torch.optim.AdamW(actor.parameters(), lr=0.001)
        hist = []
        best = -1
        for epoch in range(1, 7):
            for ix in torch.randperm(len(x)).split(256):
                supervised_step(actor, opt, x[ix].float(), g[ix])
            score = metrics(actor, val)
            hist.append({"phase": "supervised", "epoch": epoch, **score})
            if score["ndcg3"] > best:
                best = score["ndcg3"]
                best_state = copy.deepcopy(actor.state_dict())
                checkpoint(actor, seed, "supervised", epoch)
        actor.load_state_dict(best_state)
        ref = copy.deepcopy(actor).eval()
        opt = torch.optim.AdamW(actor.parameters(), lr=0.0002)
        best = -1
        for epoch in range(1, 5):
            rewards = []
            for ix in torch.randperm(len(x)).split(512):
                rewards.append(ppo_batch(actor, ref, opt, x[ix].float(), g[ix]))
            score = metrics(actor, val)
            hist.append(
                {"phase": "ppo", "epoch": epoch, **score, "mean_sampled_ndcg3": sum(rewards) / len(rewards)}
            )
            if score["ndcg3"] > best:
                best = score["ndcg3"]
                checkpoint(actor, seed, "ppo", epoch)
        history[str(seed)] = hist
        save_json(REPORT / "search-validation.json", history)
        print("finished seed", seed, "best validation", best, flush=True)
    test = load("test")
    rows = test[2]
    out = []
    for path in sorted((REPORT / "checkpoints").glob("*.pt")):
        b = torch.load(path, weights_only=True)
        if b["phase"] not in ("prior", "supervised", "ppo"):
            continue
        actor = SearchSelector()
        actor.load_state_dict(b["model"])
        a, h = metrics(actor, test, True)
        out.append(
            {
                "phase": b["phase"],
                "seed": b["seed"],
                "epoch": b["epoch"],
                "ndcg3": float(a.mean()),
                "hit1": float(h.mean()),
                "per_query": [
                    {
                        "query_hash": hashlib.sha256(r["query"].encode()).hexdigest(),
                        "domain": r["domain"],
                        "ndcg3": v,
                        "hit1": w,
                    }
                    for r, v, w in zip(rows, a.tolist(), h.tolist(), strict=True)
                ],
            }
        )
    save_json(REPORT / "search-test.json", out)


if __name__ == "__main__":
    main()
