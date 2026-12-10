from types import SimpleNamespace

import torch

from src.research.embedding_context import ContextScreen, EmbeddingAdvice


def test_same_embedding_advice_can_be_overridden_and_hidden():
    corpus = SimpleNamespace(ids=["A", "B", "C"], titles=["Anchor","Higher","Lower"],
                             encode=lambda _: torch.tensor([1.0, 0.0]))
    vectors = {"sage":torch.tensor([[1.,0.], [1.,0.], [0.,1.]])}
    observer = SimpleNamespace(offered=[1,2], ids=corpus.ids, titles=corpus.titles,
                               anchors=[0], read_ids=set())
    calls = []
    def choose(prompt, payload, validate, *args, **kwargs):
        calls.append(payload)
        return validate({"paper":"C"})
    llm = SimpleNamespace(screen=lambda *args:{0:"direct",1:"direct"},bank=lambda x:x,call=choose)
    advice = EmbeddingAdvice(corpus,vectors)
    results = {}
    for arm in ["copy-sage", "context-sage", "titles"]:
        policy = ContextScreen(llm,observer,advice,arm,20)
        results[arm] = list(policy.screen("query","gap",corpus.titles[1:]))
    assert results == {"copy-sage":[0,1], "context-sage":[1,0], "titles":[1,0]}
    assert [c["paper"] for c in calls[0]["candidates"]] == [c["paper"] for c in calls[1]["candidates"]]
    assert all("sage" in c for c in calls[0]["candidates"])
    assert all(set(c) == {"paper","title"} for c in calls[1]["candidates"])
