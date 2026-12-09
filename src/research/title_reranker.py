"""Reorder candidate paper titles against the original query, before opening any abstract."""

import threading
from functools import lru_cache
from pathlib import Path

import torch

MODEL_ID = "cross-encoder/ms-marco-MiniLM-L6-v2"
REVISION = "233902d25c440f23af6f7d6e94d2946bac0bee0a"


class TitleReranker:
    def __init__(self, path):
        from transformers import AutoModelForSequenceClassification, AutoTokenizer

        self.tokenizer = AutoTokenizer.from_pretrained(path, local_files_only=True)
        self.model = AutoModelForSequenceClassification.from_pretrained(path, local_files_only=True).eval()
        self.lock = threading.Lock()
        self.cache = {}

    def scores(self, query, titles):
        with self.lock, torch.inference_mode():
            missing = list(dict.fromkeys(t for t in titles if (query, t) not in self.cache))
            for offset in range(0, len(missing), 32):
                batch = missing[offset : offset + 32]
                encoded = self.tokenizer(
                    [query] * len(batch),
                    batch,
                    return_tensors="pt",
                    padding=True,
                    truncation=True,
                    max_length=256,
                )
                scores = self.model(**encoded).logits.flatten().tolist()
                self.cache.update({(query, t): s for t, s in zip(batch, scores, strict=True)})
            return [self.cache[(query, t)] for t in titles]


@lru_cache(maxsize=1)
def load_reranker(path):
    return TitleReranker(Path(path))


class RerankedCorpus:
    def __init__(self, corpus, reranker):
        self.corpus = corpus
        self.reranker = reranker

    def __getattr__(self, key):
        return getattr(self.corpus, key)

    def shortlist(self, query, gap, anchors, read, method, rng, *, phrases=(), groups=()):
        shortlist = self.corpus.shortlist(
            query, gap, anchors, read, method, rng, phrases=phrases, groups=groups
        )
        if method not in ("gnn", "text", "citation", "walk"):
            return shortlist
        # Keep the graph candidates and widen the static question route. Only titles go into MiniLM.
        original = self.corpus.text_order(query, phrases)
        if groups:
            joint = [
                n
                for n in self.corpus.lexical.intersection(groups)
                if n not in read and n in self.corpus.eligible
            ]
            if joint:
                original = joint
        original = original[:150]
        candidates = list(dict.fromkeys([*shortlist.nodes, *(i for i in original if i not in read)]))
        relevance = self.reranker.scores(query, [self.corpus.titles[i] for i in candidates])
        ordered = sorted(
            zip(candidates, relevance, strict=True), key=lambda p: (-p[1], self.corpus.ids[p[0]])
        )
        fused = {node: 1 / (60 + rank) for rank, node in enumerate(shortlist.nodes, 1)}
        scores = {node: 2 / (20 + rank) + fused.get(node, 0) for rank, (node, _) in enumerate(ordered, 1)}
        nodes = sorted(scores, key=lambda n: (-scores[n], self.corpus.ids[n]))[:50]
        ranks = dict(shortlist.ranks)
        ranks["question"] = {**{n: i for i, n in enumerate(original, 1)}, **ranks.get("question", {})}
        return type(shortlist)(nodes, ranks, scores)
