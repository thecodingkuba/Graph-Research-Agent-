"""Fit and select source-reward policies using exclusively native train and development slates."""

import copy
import hashlib
import json
import math

import torch
from torch.distributions import Categorical

from cache_confirmatory_slates import OUT, ROOT, RUN
from src.research.search_selector import from_bundle, query_hash


SCHEDULE = dict(
    seeds=[0, 1, 2],
    batch=64,
    supervised_epochs=8,
    ppo_epochs=12,
    draws=8,
    supervised_lr=[0.0003, 0.01],
    ppo_lr=[0.00008, 0.002],
    clip=0.2,
    value_weight=0.5,
    entropy_weight=0.005,
    reference_kl=0.02,
    ppo_passes=2,
    metric="validation Hit@8, then reciprocal rank, then earlier epoch",
    reward="first labeled source at rank r earns 1/log2(1+r); zero if absent",
)


def optimize(model, rates):
    groups = [
        [p for n, p in model.named_parameters() if n.startswith("context") == context]
        for context in (False, True)
    ]
    return torch.optim.AdamW([{"params": g, "lr": lr} for g, lr in zip(groups, rates, strict=True)])


def update(optimizer, actor, loss):
    optimizer.zero_grad()
    loss.backward()
    torch.nn.utils.clip_grad_norm_(actor.parameters(), 0.5)
    optimizer.step()


@torch.no_grad()
def metrics(model, data):
    scores = torch.cat([model.scores(x.float())[0] for x in data["x"].split(128)])
    order = scores.masked_fill(~data["valid"], -torch.inf).argsort(dim=1, descending=True, stable=True)
    gains = data["y"].gather(1, order)
    return (float(gains[:, :8].amax(1).mean()), float((gains / torch.arange(1, 51)).amax(1).mean()))


def ppo(actor, ref, opt, x, y, valid):
    masks, choices, logps, values, rewards = [], [], [], [], []
    with torch.no_grad():
        initial, val = actor.scores(x)
        prior = ref.scores(x)[0]
        available = valid.clone()
        credited = torch.zeros(len(x), dtype=torch.bool)
        for rank in range(1, SCHEDULE["draws"] + 1):
            dist = Categorical(logits=initial.masked_fill(~available, -1e8))
            a = dist.sample()
            hit = y.gather(1, a[:, None]).squeeze(1).bool()
            rewards.append((hit & ~credited).float() / math.log2(1 + rank))
            credited |= hit
            masks.append(available)
            choices.append(a)
            logps.append(dist.log_prob(a))
            values.append((val * available).sum(1) / available.sum(1))
            available = available.scatter(1, a[:, None], False)
        returns = torch.stack(rewards).flip([0]).cumsum(0).flip([0]).flatten()
        advantage = returns - torch.cat(values)
        advantage = (advantage - advantage.mean()) / advantage.std(unbiased=False).clamp_min(1e-6)
        masks, actions, old = torch.cat(masks), torch.cat(choices), torch.cat(logps)
    for _ in range(SCHEDULE["ppo_passes"]):
        # The action head is static over a slate. Recompute its logits once per query,
        # then apply each of the eight actual without-replacement choice masks.
        logits, vals = actor.scores(x)
        dist = Categorical(logits=logits.repeat(8, 1).masked_fill(~masks, -1e8))
        pred = (vals.repeat(8, 1) * masks).sum(1) / masks.sum(1)
        base = Categorical(logits=prior.repeat(8, 1).masked_fill(~masks, -1e8))
        ratio = (dist.log_prob(actions) - old).exp()
        obj = torch.minimum(ratio * advantage, ratio.clamp(0.8, 1.2) * advantage)
        kl = (dist.probs * (dist.logits - base.logits)).sum(1)
        update(
            opt,
            actor,
            -obj.mean()
            + 0.5 * (pred - returns).square().mean()
            + 0.02 * kl.mean()
            - 0.005 * dist.entropy().mean(),
        )
    return float(torch.stack(rewards).sum(0).mean())


def fit_seed(actor, bundle, train, val, seed, dst):
    history = []
    for phase, epochs, rates in [
        ("supervised", 8, SCHEDULE["supervised_lr"]),
        ("ppo", 12, SCHEDULE["ppo_lr"]),
    ]:
        ref = copy.deepcopy(actor).eval()
        opt = optimize(actor, rates)
        best = (-1, -1)
        eligible = (
            (train["y"].sum(1) > 0).nonzero().flatten()
            if phase == "supervised"
            else torch.arange(len(train["x"]))
        )
        for epoch in range(1, epochs + 1):
            rewards = []
            for ix in eligible[torch.randperm(len(eligible))].split(SCHEDULE["batch"]):
                x, y, valid = train["x"][ix].float(), train["y"][ix], train["valid"][ix]
                if phase == "ppo":
                    rewards.append(ppo(actor, ref, opt, x, y, valid))
                else:
                    scores = actor.scores(x)[0].masked_fill(~valid, -1e8)
                    update(
                        opt,
                        actor,
                        -((y / y.sum(1, keepdim=True)) * scores.log_softmax(1)).sum(1).mean(),
                    )
            result = metrics(actor, val)
            history.append(
                dict(
                    phase=phase,
                    epoch=epoch,
                    hit8=result[0],
                    mrr=result[1],
                    sampled_reward=sum(rewards) / len(rewards) if rewards else None,
                )
            )
            if result > best:
                best = result
                state = copy.deepcopy(actor.state_dict())
                torch.save(
                    dict(bundle, model=state, seed=seed, phase="wide-" + phase, epoch=epoch),
                    dst / f"{phase}-s{seed}.pt",
                )
        actor.load_state_dict(state)
        print(seed, phase, best, flush=True)
    return history


def main():
    torch.set_num_threads(3)
    dst = OUT / "checkpoints"
    dst.mkdir(exist_ok=True)
    (OUT / "training-protocol.json").write_text(json.dumps(SCHEDULE, indent=2) + "\n")
    train, val = [torch.load(RUN / f"{split}-slates.pt", weights_only=True) for split in ("train", "val")]
    assert train["valid"].sum(1).min() >= 8
    assert not {p for row in train["ids"] for p in row} & {p for row in val["ids"] for p in row}
    history = {}
    new_questions = json.loads((OUT / "native-source-queries.json").read_text())
    for seed in SCHEDULE["seeds"]:
        torch.manual_seed(224 + seed)
        bundle = torch.load(
            ROOT / f"agent_outputs/scaled-selector-20261209/checkpoints/supervised-s{seed}.pt",
            weights_only=True,
        )
        actor = from_bundle(bundle, graph=True)
        hashes = set(bundle["training_query_hashes"].splitlines())
        hashes.update(query_hash(row["query"]) for row in new_questions)
        bundle.update(
            training_query_hashes="\n".join(sorted(hashes)),
            training_manifest_sha256=hashlib.sha256(
                (OUT / "native-source-queries.json").read_bytes()
            ).hexdigest(),
        )
        history[seed] = fit_seed(actor, bundle, train, val, seed, dst)
        (OUT / "training.json").write_text(json.dumps(history, indent=2) + "\n")


if __name__ == "__main__":
    main()
