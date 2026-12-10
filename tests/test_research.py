import json

import numpy as np
import pandas as pd
import pytest
import torch
from torch_geometric.data import Data

from src.models.gnn import LinkModel
from src.research.language import LanguageModel, EvidenceSpan
from src.research.policy import Selector, ppo_update
from src.research.retrieval import Corpus, RANKERS
from src.research.session import run_session


class Encoder:
    def encode(self, texts):
        return np.stack(
            [
                np.random.default_rng(sum(map(ord, text))).normal(size=768).astype("float32")
                for text in texts
            ]
        )


@pytest.fixture
def dataset(tmp_path):
    n = 12
    edge = torch.stack([torch.arange(n - 1), torch.arange(1, n)])
    x = torch.tensor(Encoder().encode([str(i) for i in range(n)]))
    data = Data(x=x, edge_index=edge, year=torch.tensor([2020] * (n - 1) + [2024]), num_nodes=n)
    torch.save(data, tmp_path / "graph.pt")
    papers = pd.DataFrame(
        {
            "openalex_id": [f"W{i}" for i in range(n)],
            "title": [f"Paper {i}" for i in range(n)],
            "abstract": [f"Finding {i}." for i in range(n - 1)] + ["Future finding."],
        }
    )
    papers.to_parquet(tmp_path / "papers.parquet")
    return tmp_path


class Reader:
    tokens = 0
    model = "fixture"

    def gap(self, query, evidence, previous, reads):
        return f"gap after {len(evidence)}"

    def read(self, query, gap, paper_id, title, abstract):
        return [EvidenceSpan(0, len(abstract), abstract, "topic", abstract, "", "supports")]

    def judge(self, query, old, new):
        assert new[0]["paper_id"] not in {e["paper_id"] for e in old}
        return (2 if not old else 1), "fixture"

    def write(self, query, evidence):
        return {
            "findings": [{"text": evidence[0]["excerpt"], "refs": [1]}],
            "hypotheses": [],
            "limitations": [],
        }


def checkpoint(directory, kind):
    model = LinkModel(torch.zeros(768), torch.ones(768), encoder=kind, hidden=16)
    cfg = {
        "split_meta": {"num_nodes": 12, "years": {"train": [2019]}},
        "encoder": kind,
        "decoder": "mlp",
        "hidden": 16,
        "layers": 2,
        "heads": 4,
        "dropout": 0.2,
        "no_age": False,
        "degree": False,
        "direction": "undirected",
    }
    path = directory / kind
    path.mkdir()
    (path / "config.json").write_text(json.dumps(cfg))
    torch.save(model.state_dict(), path / "model.pt")
    return path


def test_all_rankers_mask_read_and_future(dataset):
    corpus = Corpus(dataset, cutoff=2020, encoder=Encoder())
    corpus.walk = torch.nn.functional.normalize(torch.randn(12, 256))
    for kind in ("mlp", "sage", "gat"):
        corpus._load_model(checkpoint(dataset, kind))
        methods = [m for m in RANKERS if m.startswith(kind + "-") or (kind == "sage" and "-" not in m)]
        for m in methods:
            ranked = corpus.shortlist("research", "gap", [0], {1}, m, np.random.default_rng(0))
            assert ranked.nodes
            assert not set(ranked.nodes) & {0, 1, 11}
            assert len(set(ranked.nodes)) == len(ranked.nodes)
    for m in ("text", "text-fixed", "gnn", "gnn-fixed", "citation", "walk"):
        assert 11 not in corpus.shortlist("q", "gap", [0], set(), m, np.random.default_rng(0)).nodes


def test_train_only_judge_and_actual_parameter_update(dataset):
    corpus = Corpus(dataset, checkpoint=checkpoint(dataset, "sage"), encoder=Encoder())
    torch.manual_seed(3)
    policy = Selector()
    llm = Reader()
    state, trajectory = run_session(corpus, llm, "q", "gnn", 3, policy=policy, train=True)
    assert [step["bank_size_before"] for step in state["steps"]] == [0, 1, 2]
    assert [d.reward for d in trajectory] == [2, 1, 1]
    before = policy.actor.weight.detach().clone()
    metrics = ppo_update(policy, torch.optim.Adam(policy.parameters()), [trajectory])
    assert metrics["decisions"] == 3 and not torch.equal(before, policy.actor.weight)

    def never_judge(*_):
        raise AssertionError("Deployment called the training judge")

    llm.judge = never_judge
    state, _ = run_session(corpus, llm, "q", "gnn", 2, policy=policy, fixed_budget=True, checkpoints=[1, 2])
    assert len(state["evidence"]) == 2 and set(state["briefs"]) == {"1", "2"}


def test_sentence_ids_expose_exact_original_spans():
    llm = LanguageModel("unused")
    row = {"sentence_id": 2, "facet": "topic", "claim": "result", "qualifier": "", "relation": "supports"}
    llm.call = lambda instruction, payload, validate, limit, **kwargs: validate({"records": [row]})
    abstract = "First result. Second result! Third without punctuation"
    (span,) = llm.read("q", "gap", "W1", "t", abstract)
    assert abstract[span.start : span.end] == span.excerpt == "Second result!"
    assert span.facet == "topic"
    row["sentence_id"] = "Second result!"
    assert llm.read("q", "gap", "W1", "t", abstract) == [span]
    row["sentence_id"] = 99
    assert llm.read("q", "gap", "W1", "t", abstract) == []


def test_gap_planner_sees_reads_even_when_the_bank_is_empty(dataset):
    corpus = Corpus(dataset, encoder=Encoder())
    reader = Reader()
    history = []
    reader.read = lambda *_: []
    reader.write = lambda *_: {"findings": [], "hypotheses": [], "limitations": []}

    def search(query, bank, previous, reads):
        assert bank == []
        history.append(reads)
        return "new search"

    reader.gap = search
    state, _ = run_session(corpus, reader, "question", "text", 2, fixed_budget=True)
    assert history[0] == []
    assert history[1] == [{"search": "new search", "title": state["steps"][0]["title"], "excerpts": 0}]


def test_schema_fallback_and_validated_cache(tmp_path):
    from requests import Response

    sent = []
    llm = LanguageModel("https://fixture.invalid/v1", cache_dir=tmp_path)

    def post(url, **kwargs):
        kind = kwargs["json"]["response_format"]["type"]
        sent.append(kind)
        result = Response()
        result.status_code = 400 if kind == "json_schema" else 200
        result._content = json.dumps(
            {"choices": [{"message": {"content": json.dumps({"gap": "retrieval"})}}]}
        ).encode()
        return result

    llm.session.post = post
    for _ in range(2):
        assert llm.call("gap", {}, lambda obj: obj["gap"], schema={"type": "object"}) == "retrieval"
    assert sent == ["json_schema", "json_object"]


def test_evidence_coverage_uses_families_and_adjudicated_grades():
    from scripts.score_research import summarize

    keys, briefs = [], []
    for i, (family, grade) in enumerate([("A", 1), ("A", 1), ("B", 0)]):
        for arm, bit in [("gnn", 0), ("ppo", grade)]:
            uid = f"brief-{i}-{arm}"
            keys.append({"id": uid, "family": family, "query_index": i, "arm": arm, "budget": 5})
            briefs.append({"id": uid, "facets": ["answer supported"], "grades": [bit]})
    result = summarize(keys, briefs, None, "gnn")
    measured = next(row for row in result["briefs"] if row["arm"] == "ppo")
    assert measured["coverage"] == measured["paired_delta"] == 0.5
    assert measured["citation_support_precision"] is None
    briefs[1].update(claim_review=[{"supported": 0}], constraint_review=[{"violated": 1}])
    reviewed = next(row for row in summarize(keys, briefs, None, "gnn")["briefs"] if row["arm"] == "ppo")
    assert reviewed["citation_support_precision"] == 0 and reviewed["constraint_violations"] == 1
    briefs[0]["grades"] = [None]
    with pytest.raises(ValueError):
        summarize(keys, briefs, None, "gnn")


def test_ppo_restart_replays_saved_episodes_and_optimizer(dataset, monkeypatch):
    from contextlib import nullcontext
    import sys
    from pathlib import Path

    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
    import train_research_policy as trainer

    graph_weights = checkpoint(dataset, "sage")
    monkeypatch.setattr(trainer, "load_corpus", lambda args, method: Corpus(dataset, checkpoint=graph_weights, encoder=Encoder()))
    monkeypatch.setattr(trainer, "local_endpoint", lambda: nullcontext("fixture"))
    monkeypatch.setattr(trainer, "LanguageModel", lambda *a, **k: Reader())
    monkeypatch.setattr(trainer, "validation_coverage", lambda *a: 0.5)
    manifest = dataset / "queries.json"
    manifest.write_text(json.dumps([{"family":"a","split":"train","query":"qa"},
                                    {"family":"b","split":"train","query":"qb"},
                                    {"family":"c","split":"val","query":"qc","facets":["fc"]}]))
    def invoke(out, *extra):
        monkeypatch.setattr(sys, "argv", ["train", str(manifest), "--out", str(dataset/out), "--updates","2",
                                         "--episodes","2","--reads","2", *extra])
        trainer.main()

    invoke("direct")
    invoke("resumed", "--collect-first", "1")
    assert (dataset/"resumed/update-1/train-0/experience.pt").is_file()
    invoke("resumed", "--resume", "--through-update", "1")
    invoke("resumed", "--resume")
    a, b = [torch.load(dataset/out/"trainer.pt", weights_only=True) for out in ("direct","resumed")]
    assert a["history"] == b["history"]
    assert a["question_rng"] == b["question_rng"]
    assert torch.equal(a["torch_rng"], b["torch_rng"])
    for name in a["last"]["model"]:
        assert torch.equal(a["last"]["model"][name], b["last"]["model"][name])


def test_resumed_evaluation_keeps_the_same_blinded_packets(dataset, monkeypatch):
    import sys
    from contextlib import nullcontext
    from pathlib import Path

    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
    import evaluate_research as evaluator

    monkeypatch.setattr(evaluator, "Corpus", lambda path, **kw: Corpus(path, encoder=Encoder(), **kw))
    monkeypatch.setattr(evaluator, "local_endpoint", lambda: nullcontext("fixture"))
    reader = Reader()
    reader.bank = LanguageModel.bank
    monkeypatch.setattr(evaluator, "LanguageModel", lambda *args, **kwargs: reader)
    manifest = dataset / "eval.json"
    manifest.write_text(json.dumps([{"query":f"query {i}","family":f"f{i}","split":"test","facets":["x"]}
                                    for i in range(2)]))
    def run(dest, *flags):
        monkeypatch.setattr(sys, "argv", ["eval", str(manifest), "--data-dir",str(dataset),"--arms","text","degree",
                                         "--next-read","degree","cosine","--budgets","1","2",
                                         "--out",str(dataset/dest), *flags])
        evaluator.main()
    run("single")
    run("staged", "--through-question", "1")
    assert (dataset/"staged/completed-question-0.json").is_file()
    assert not (dataset/"staged/usage.json").exists()
    run("staged", "--resume")
    for name in ("review.json", "review-key.json", "next-read-review.json"):
        assert (dataset/"staged"/name).read_bytes() == (dataset/"single"/name).read_bytes()


def test_focused_retrieval_respects_visibility_and_can_abstain(dataset, monkeypatch):
    monkeypatch.setenv("RESEARCH_RETRIEVAL", "focused-v4")
    corpus=Corpus(dataset,cutoff=2020,encoder=Encoder())
    assert 11 not in corpus.lexical.search("future finding")
    llm=Reader()
    llm.focus=lambda _: ("paper finding",)
    llm.screen=lambda query,gap,titles: {0:"bridge"} if titles else {}
    llm.write=lambda *_: {"findings":[],"hypotheses":[],"limitations":["No direct evidence."]}
    state,_=run_session(corpus,llm,"Which paper has a finding?","text",3,fixed_budget=True)
    assert len({s["picked"] for s in state["steps"]}) == 3
    assert all(s["selection"]["title_assessment"] == "bridge" for s in state["steps"])
    strict,_=run_session(corpus,llm,"Which paper has a finding?","text",3,fixed_budget=True,focused_retry=True)
    assert not strict["steps"] and strict["stop_reason"] == "no relevant title after two candidate pools"


def test_reviewer_keeps_failed_attempt_and_records_recovery(tmp_path, monkeypatch):
    from src.research import quality,session
    state={"answer":{"findings":[],"hypotheses":[],"limitations":["Gap"]},"steps":[{}]*4,"evidence":[{}],
           "query":"q","method":"gnn","read_budget":4,"seed":0}
    monkeypatch.setattr(quality,"audit",lambda state,*_: {"claims":[],"reads":[],"integrity_errors":[]})
    def nav(state,llm):
        return {"unjustified_reads":[] if state.get("good") else [1,2,3],"drifting_searches":[]}
    monkeypatch.setattr(quality,"navigation",nav)
    attempts=[]
    def rerun(*args,policy=None,focused_retry=False,**kw):
        assert focused_retry
        attempts.append(policy)
        return {**state,"good":policy is None}, []
    monkeypatch.setattr(session,"run_session",rerun)
    policy=object()
    result=quality.review_and_retry(state,object(),object(),tmp_path,policy)
    assert attempts == [policy,None]
    assert result["selected"] == "ranked-recovery" and result["attempts"][0]["issues"]
    assert (tmp_path/"original/assessment.json").is_file()
    assert (tmp_path/"focused/assessment.json").is_file()


def test_revised_reward_requires_a_valid_new_source_id(monkeypatch):
    monkeypatch.setenv("RESEARCH_RETRIEVAL","focused-v4")
    m=LanguageModel("unused")
    new={"evidence_id":1,"paper_id":"W1","title":"Example","excerpt":"The method uses inverse variance weighting."}
    def reply(instruction,payload,validate,*args,**kwargs):
        if "sentence_id" in kwargs["schema"]["properties"]:
            return validate({"sentence_id":0})
        return validate({"score":1,"reason":"Some detail"})
    m.call=reply
    assert m.judge("q",[new],[{**new,"evidence_id":2}])[0]==0
    assert m.judge("q",[],[new])[0]==1

def test_intent_extracts_primary_question_and_preserves_standalone_query():
    model = LanguageModel("unused")
    prompts = []
    def capture(instruction, payload, validate, *args, **kwargs):
        prompts.append(payload["original_question"])
        return validate({"subject":["LLM"], "mechanism":["memory"]})
    model.call = capture
    first = "Improve persistent memory in LLM agents."
    assert model.intent(first + " Explore reinforcement learning and database systems.") == (("LLM",), ("memory",))
    model.intent(first)
    assert prompts == [first, first]


def test_joint_concepts_require_both_and_respect_snapshot(tmp_path):
    from src.research.lexical import LiteratureIndex
    (tmp_path/"papers.parquet").write_bytes(b"joint concepts regression")
    index = LiteratureIndex(tmp_path, 2020,
        ["LLM memory","LLM","memory","agent memory","LLM","future LLM memory"],
        ["","","","","stores memories",""], {0,1,2,3,4})
    assert set(index.intersection((("LLM","agent"),("memory","memories")))) == {0,3,4}
    index.db.close()


def test_audit_reports_missing_evidence_and_unknown_paper(dataset):
    from src.research.quality import audit
    corpus = Corpus(dataset, encoder=Encoder())
    steps = [{"step":i, "picked":paper, "shortlist":[{"id":paper}],
              "bank_size_before":0, "evidence_ids":[1]} for i,paper in enumerate(("W1","W99"),1)]
    result = audit({"steps":steps,"evidence":[]}, corpus, None, grade_reads=False)
    assert result["integrity_errors"] == ["Missing excerpt 1 at read 1","Unknown corpus paper at read 2"]

def test_search_concepts_remove_generic_goals_and_keep_compound_heads():
    from src.research.lexical import normalize_concepts
    assert normalize_concepts((("LLM","large language models"),("persistent memory","improvement"))) == (
        ("LLM","large language models"), ("persistent memory","memory"))
    assert normalize_concepts((("LLM",),("improvement",))) == ()

def test_grounded_findings_cannot_reverse_background_and_contribution(monkeypatch):
    monkeypatch.setenv("RESEARCH_RETRIEVAL","grounded-v7")
    model = LanguageModel("unused")
    def select(instruction,payload,validate,*args,**kwargs):
        return validate({"finding_ids":[1,1],"experiments":[{"method":"ranked replay","comparator":"ranked replay",
            "outcome":"recall","refs":[1]}],"open_questions":["Which records were retained?"]})
    model.call = select
    excerpt = "In prior work, transitions were uniformly sampled."
    result = model.write("Which experiences should be retained?",[{"evidence_id":1,"paper_id":"W1","title":"Replay","excerpt":excerpt}])
    assert result["findings"] == [{"text":f"“{excerpt}”","refs":[1]}]
    assert result["hypotheses"] == []


def test_evaluation_audit_preserves_first_attempt_and_reuses_receipt(tmp_path, monkeypatch):
    import importlib
    from pathlib import Path

    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
    evaluator = importlib.import_module("evaluate_research")
    trace_dir = tmp_path / "q0-gnn"
    trace_dir.mkdir()
    trace = trace_dir / "trace.json"
    trace.write_text(json.dumps({"steps": [], "evidence": [], "answer": {"limitations": ["No evidence."]}}))
    original = trace.read_bytes()
    counts = []
    def annotate(*args):
        counts.append(1)
        return {"reads": [], "claims": [], "proposals": [], "integrity_errors": []}
    monkeypatch.setattr(evaluator, "audit", annotate)
    sessions = [{"query_index":0, "arm":"gnn", "reads":0}]
    for _ in range(2):
        evaluator.audit_first_attempts(tmp_path, sessions, object(), None)
    assert trace.read_bytes() == original
    assert counts == [1]
    summary = json.loads((tmp_path / "trajectory-audit" / "summary.json").read_text())
    assert summary[0]["issues"] == ["No paper inspected"]


def test_review_repairs_a_failed_proposal_without_spending_more_reads(tmp_path, monkeypatch):
    from src.research import quality, session
    evidence = [{"evidence_id":1, "paper_id":"W1", "title":"Paper", "excerpt":"A result."}]
    state = {"query":"q","method":"gnn","seed":0,"read_budget":1,"steps":[{}],"evidence":evidence,
             "answer":{"findings":[{"text":"A result.","refs":[1]}],"hypotheses":[{"text":"Try X?","refs":[1]}],"limitations":[]}}
    audit = {"integrity_errors":[],"reads":[],"claims":[{"text":"A result.","supported":True,"relevant":True}],
             "proposals":[{"text":"Try X?","motivated":False,"tentative":True}]}
    monkeypatch.setattr(quality,"audit",lambda *a:audit)
    monkeypatch.setattr(quality,"navigation",lambda *a:{"unjustified_reads":[],"drifting_searches":[]})
    monkeypatch.setattr(session,"run_session",lambda *a,**kw:(state,[]))
    report=quality.review_and_retry(state,None,None,tmp_path)
    assert report["selected"]=="original-evidence-only"
    retained=json.loads((tmp_path/report["selected"]/"trace.json").read_text())
    assert retained["answer"]["findings"]==state["answer"]["findings"] and retained["answer"]["hypotheses"]==[]
    assert report["attempts"][-1]["additional_reads"]==0 and state["answer"]["hypotheses"]


def test_publication_marks_unanswered_query_clauses():
    from src.research.publication import qualify_brief, render_scope
    state = {"query":"Improve agent memory. Avoid base-model training.","evidence":[],
             "answer":{"findings":[],"hypotheses":[],"limitations":["No excerpts."]}}
    checked = qualify_brief(state,None)
    assert len(checked["question_coverage"]) == 2
    assert render_scope(checked["question_coverage"]).count("No retained excerpt directly establishes this.")==2


def test_scoped_max_reward_tracks_a_verified_in_scope_mechanism():
    from src.research.reward import scoped_gain
    class Judge:
        bank = staticmethod(LanguageModel.bank)
        def call(self,instruction,payload,validate,*a,**kw):
            if "words" in payload:
                return validate({"ids":[1]})
            return validate({"quote":payload["new_source"][0]["text"],"material":True,
                             "same_setting":False,"transferable":False})
    def paper(title,excerpt):
        return {"paper_id":"W","evidence_id":1,"title":title,"excerpt":excerpt}
    m=Judge()
    e=paper("Prioritized Experience Replay","We replay important experience transitions more frequently.")
    assert scoped_gain(m,"How does experience replay prioritize transitions?",[],[e],2,"candidate")[0] == 2
    e=paper("Robust Distances for Cancer Data","The distance between biomedical samples affects classification.")
    assert scoped_gain(m,"Which features and distance measures separate movement behaviors across recordings?",
                       [],[e],2,"candidate")[0] == 0


def test_paper_graph_policy_uses_both_vectors(dataset):
    from src.research.policy import PaperGraphSelector

    corpus = Corpus(dataset, checkpoint=checkpoint(dataset, "sage"), encoder=Encoder())
    policy = PaperGraphSelector(corpus.graph.shape[1])
    shortlist = corpus.shortlist("q", "gap", [0], set(), "gnn", np.random.default_rng(0))
    features = policy.candidate_features(corpus, "q", "gap", shortlist, set(), 1.0)
    assert torch.equal(features[:, :768], corpus.x[shortlist.nodes])
    assert torch.equal(features[:, 1536:-8], corpus.graph[shortlist.nodes])
    state, _ = run_session(corpus, Reader(), "q", "gnn", 1, policy=policy)
    step = state["steps"][0]
    probs = step["selection"]["action_probabilities"]
    assert step["shortlist"][np.argmax(probs)]["id"] == step["picked"]
