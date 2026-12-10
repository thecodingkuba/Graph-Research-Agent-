"""A scientific-search actor initialized from a frozen query/title relevance model."""

import hashlib
import math
import re
import threading
from functools import lru_cache
from pathlib import Path

import torch
from torch import nn
from torch.distributions import Categorical

from src.research.title_reranker import REVISION

SCHEMA = "scientific-search-selector-v1"
FEATURES = 390  # Base logit, 384-dimensional pooled representation, five lexical features.
WORDS = re.compile(r"[^\W_]+")


def lexical(query, title):
    q = WORDS.findall(query.casefold())
    t = WORDS.findall(title.casefold())
    qs, ts = set(q), set(t)
    hits = len(qs & ts)
    qb = set(zip(q, q[1:]))
    tb = set(zip(t, t[1:]))
    return [
        hits / max(1, len(qs)),
        hits / max(1, len(ts)),
        len(qb & tb) / max(1, len(qb)),
        min(1, len(q) / 40),
        min(1, len(t) / 60),
    ]


class SearchEncoder:
    def __init__(self, path, device="cpu"):
        from transformers import AutoModelForSequenceClassification, AutoTokenizer

        self.tokenizer = AutoTokenizer.from_pretrained(path, local_files_only=True)
        self.model = (
            AutoModelForSequenceClassification.from_pretrained(path, local_files_only=True).eval().to(device)
        )
        self.device = device
        self.lock = threading.Lock()

    @torch.inference_mode()
    def pairs(self, queries, titles):
        with self.lock:
            encoded = self.tokenizer(
                queries, titles, padding=True, truncation=True, max_length=160, return_tensors="pt"
            ).to(self.device)
            hidden = self.model.bert(**encoded).pooler_output
            prior = self.model.classifier(hidden)
            words = torch.tensor(
                [lexical(q, t) for q, t in zip(queries, titles, strict=True)], dtype=torch.float
            )
            return torch.cat([prior.float().cpu(), hidden.float().cpu(), words], dim=1)


@lru_cache(maxsize=1)
def load_search_encoder(path):
    return SearchEncoder(Path(path))


class SearchCorpus:
    """Use exactly the existing graph shortlist; the policy sees only each candidate title."""

    def __init__(self, corpus, encoder):
        self.corpus = corpus
        self.encoder = encoder
        self.cache = {}

    def __getattr__(self, name):
        return getattr(self.corpus, name)

    def features(self, query, gap, shortlist, read, remaining):
        missing = [n for n in shortlist.nodes if (query, n) not in self.cache]
        if missing:
            x = self.encoder.pairs([query] * len(missing), [self.corpus.titles[n] for n in missing])
            self.cache.update({(query, n): v for n, v in zip(missing, x, strict=True)})
        static = torch.stack([self.cache[query, n] for n in shortlist.nodes])
        earlier = [set(WORDS.findall(self.corpus.titles[n].casefold())) for n in read]
        gap_words = set(WORDS.findall((gap or query).casefold()))
        states = []
        for i, n in enumerate(shortlist.nodes, 1):
            words = set(WORDS.findall(self.corpus.titles[n].casefold()))
            overlap = max((len(words & old) / max(1, len(words | old)) for old in earlier), default=0.0)
            ranks = [shortlist.ranks.get(r, {}).get(n) for r in ("question", "gap", "citation", "embedding")]
            scaled = [1 / math.log2(1 + r) if r else 0.0 for r in ranks]
            states.append(
                [
                    1 / i,
                    *scaled,
                    len(words & gap_words) / max(1, len(gap_words)),
                    overlap,
                    overlap * remaining,
                ]
            )
        return torch.cat((static, torch.tensor(states, dtype=static.dtype)), dim=-1)


class SearchSelector(nn.Module):
    def __init__(self):
        super().__init__()
        self.body = nn.Sequential(nn.Linear(FEATURES - 1, 96), nn.Tanh())
        self.actor = nn.Linear(96, 1)
        self.critic = nn.Linear(96, 1)
        nn.init.zeros_(self.actor.weight)
        nn.init.zeros_(self.actor.bias)

    def scores(self, x):
        hidden = self.body(x[..., 1:FEATURES])
        # Preserve the pretrained ordering at initialization and bound the learned correction.
        logits = x[..., 0] / 2 + 5 * torch.tanh(self.actor(hidden).squeeze(-1) / 5)
        return logits, self.critic(hidden).squeeze(-1)

    def forward(self, x):
        logits, values = self.scores(x)
        return Categorical(logits=logits), values.mean(dim=-1)


class GraphSearchSelector(SearchSelector):
    def __init__(self):
        super().__init__()
        self.context_actor = nn.Parameter(torch.zeros(8))
        self.context_critic = nn.Parameter(torch.zeros(8))

    def scores(self, x):
        scores, values = super().scores(x)
        state = x[..., FEATURES:]
        return scores + state @ self.context_actor, values + state @ self.context_critic


def from_bundle(bundle, *, graph=False):
    if bundle.get("schema") != SCHEMA or bundle.get("encoder_revision") != REVISION:
        raise ValueError("Incompatible scientific search checkpoint or feature encoder")
    weights = bundle["model"]
    if "context_actor" in weights:
        model = GraphSearchSelector().eval()
    elif graph:
        model = GraphSearchSelector().eval()
        weights = {
            **weights,
            "context_actor": model.context_actor.detach(),
            "context_critic": model.context_critic.detach(),
        }
    else:
        model = SearchSelector().eval()
    model.load_state_dict(weights)
    model.wide_policy = bundle.get("phase") in ("wide-supervised", "wide-ppo", "online-ppo")
    return model


def query_hash(query):
    normalized = " ".join(sorted(WORDS.findall(query.casefold())))
    return hashlib.sha256(normalized.encode()).hexdigest()


def corpus_for_selector(corpus, policy, encoder_path=None):
    if not isinstance(policy, SearchSelector):
        return corpus
    path = encoder_path or Path.home() / ".cache/graph-research-agent/title-reranker"
    return SearchCorpus(corpus, load_search_encoder(path))
