"""Paired, source-clustered inference for the registered retrieval and agent contrasts."""

import itertools
from collections import defaultdict

import numpy as np
from scipy.stats import beta, binomtest


def by_group(data, groups):
    buckets = defaultdict(list)
    for q, value in data.items():
        buckets[groups[q]].append(value)
    return {g: float(np.mean(v)) for g, v in sorted(buckets.items())}


def bootstrap(values, draws=20000):
    a = np.asarray(values, dtype=float)
    rng = np.random.default_rng(224)
    return np.concatenate(
        [a[rng.integers(len(a), size=(min(500, draws - i), len(a)))].mean(1) for i in range(0, draws, 500)]
    )


def intervals(draws):
    q = np.quantile(draws, [0.025, 0.975, 0.05 / 6, 1 - 0.05 / 6])
    return {"ci95": q[:2].tolist(), "simultaneous_ci": q[2:].tolist()}


def paired_p(values):
    a = np.asarray(values, dtype=float)
    nz = a[np.abs(a) > 1e-12]
    if not len(nz):
        return 1.0
    if np.allclose(abs(nz), abs(nz[0])):
        return float(binomtest(int(sum(nz > 0)), len(nz), 0.5).pvalue)
    threshold = abs(nz.sum()) - 1e-10
    if len(nz) <= 17:
        extreme = sum(
            abs(np.dot(sign, nz)) >= threshold for sign in itertools.product((-1.0, 1.0), repeat=len(nz))
        )
        return float(extreme / 2 ** len(nz))
    rng = np.random.default_rng(225)
    extreme = 0
    for _ in range(200):
        signs = 2 * rng.integers(2, size=(500, len(nz)), dtype=np.int8) - 1
        extreme += int(np.count_nonzero(abs((signs * nz).sum(1)) >= threshold))
    return (1 + extreme) / 100001


def topic_sensitivity(per_group, topic):
    clusters = defaultdict(list)
    for g, value in per_group.items():
        clusters[topic[g]].append(value)
    totals = np.array([sum(v) for v in clusters.values()])
    counts = np.array([len(v) for v in clusters.values()])
    rng = np.random.default_rng(226)
    ids = rng.integers(len(counts), size=(20000, len(counts)))
    sampled = totals[ids].sum(1) / counts[ids].sum(1)
    leave_out = (totals.sum() - totals) / (counts.sum() - counts)
    return dict(
        topics=len(clusters),
        ci95=np.quantile(sampled, [0.025, 0.975]).tolist(),
        leave_one_topic_out_range=[float(leave_out.min()), float(leave_out.max())],
    )


def compare(left, right, groups, topic=None):
    if left.keys() != right.keys() or not left:
        raise ValueError("Unpaired primary comparison")
    contrasts = by_group({k: left[k] - right[k] for k in left}, groups)
    a = np.array(list(contrasts.values()))
    wins, losses = int(sum(a > 1e-12)), int(sum(a < -1e-12))
    d = dict(
        queries=len(left),
        groups=len(a),
        left=float(np.mean(list(by_group(left, groups).values()))),
        right=float(np.mean(list(by_group(right, groups).values()))),
        delta=float(a.mean()),
        wins=wins,
        losses=losses,
        ties=len(a) - wins - losses,
        p=paired_p(a),
        **intervals(bootstrap(a)),
    )
    # A conservative upper bound on absolute population difference for sparse discordances.
    # |E[D]| <= P(D!=0) for independent bounded source-components.
    d["disagreement_upper_98_33"] = (
        float(beta.ppf(1 - 0.05 / 3, wins + losses + 1, len(a) - wins - losses))
        if wins + losses < len(a)
        else 1.0
    )
    if topic:
        d["topic_sensitivity"] = topic_sensitivity(contrasts, topic)
    return d


def holm(results):
    order = sorted(results, key=lambda k: results[k]["p"])
    acc = 0.0
    for i, k in enumerate(order):
        acc = max(acc, min(1.0, results[k]["p"] * (len(order) - i)))
        results[k]["holm_p"] = acc


def topics(rows, texts, vectors):
    from scipy.cluster.vq import kmeans2

    lookup = {q: np.asarray(v, dtype=float) for q, v in zip(texts, vectors, strict=True)}
    buckets = defaultdict(list)
    for row in rows:
        buckets[row["group"]].append(lookup[row["query"]])
    keys = sorted(buckets)
    a = np.stack([np.mean(buckets[k], axis=0) for k in keys])
    a -= a.mean(axis=0)
    u, s, _ = np.linalg.svd(a, full_matrices=False)
    reduced = u[:, :32] * s[:32]
    _, labels = kmeans2(reduced, 30, minit="++", iter=50, seed=224)
    return {k: int(label) for k, label in zip(keys, labels, strict=True)}
