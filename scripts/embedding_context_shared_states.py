"""Compare all selectors on identical real slates before the first and sixth reads."""
import argparse
from collections import defaultdict
import hashlib
import json
import os
from types import SimpleNamespace

import numpy as np
import torch
from run_embedding_context import OUT, MANIFEST, load_vectors
from run_research import ROOT
from score_research import interval
from src.research.embedding_context import ARMS, ContextScreen, EmbeddingAdvice, METHODS
from src.research.language import LanguageModel, local_endpoint, object_schema
from src.research.retrieval import Corpus
from src.research.session import save_json
from train_research_policy import questions

REFERENCE=ROOT/"agent_outputs/overnight-20261209/bounded-run/test/ranked-u0-s0-ordinary"
DEST=OUT/"shared-states"


class SavedScreen:
    def __init__(self,llm,kind):
        self.llm=llm
        self.kind=kind
    def __getattr__(self,k):
        return getattr(self.llm,k)
    def screen(self,query,gap,titles):
        return {i:self.kind for i in range(len(titles))}


def review(llm, q, gap, prior, title, abstract):
    def valid(x):
        grade=x["grade"]
        if type(grade)!=int or grade not in (0,1,2):
            raise ValueError("Invalid next-read grade")
        witness=x["witness"].strip()
        if grade and (len(witness.split())<4 or witness not in abstract):
            grade=0
        return {"grade":grade,"witness":witness if grade else "",
                "start":abstract.find(witness) if grade else None,"proposed":x["grade"]}
    return llm.call("Assess this one candidate abstract for the original question and current gap, given the evidence "
                    "already available. Score 2 for a concrete new answer to a requested mechanism or outcome in the "
                    "right setting, 1 for a partial detail or a specific transferable method, 0 for background, "
                    "duplication or off-topic material. For a positive score give an exact supporting substring of "
                    "at least four words from the candidate abstract, without quotation marks around it.",
                    {"question":q,"gap":gap,"prior_evidence":llm.bank(prior),"candidate_title":title,
                     "candidate_abstract":abstract},valid,180,schema=object_schema(
                     grade={"type":"integer","enum":[0,1,2]},witness={"type":"string","maxLength":340}))


def main():
    os.environ["RESEARCH_RETRIEVAL"]="grounded-v7"
    torch.set_num_threads(1)
    DEST.mkdir(parents=True,exist_ok=True)
    tests=[q for q in questions(MANIFEST) if q["split"]=="test"]
    corpus=Corpus(ROOT/"data/processed_50k")
    advisor=EmbeddingAdvice(corpus,load_vectors(corpus))
    plan={"states":"Twenty previously frozen ranked GraphSAGE reading traces, before reads one and six. All thirteen selectors receive exactly the recorded screened papers and identical genuine past evidence. Reuse the recorded direct or bridge screen. Paper order seen by the choosing LLM is independently hashed. Judge every feasible candidate with its real abstract and no method labels. Positive grades require an exact supporting source substring. These are one-step, automated grades. Trajectory results come from new independent rollouts.",
          "arms":list(ARMS),"reference_trace_sha256":{str(i):hashlib.sha256((REFERENCE/f'q{i:02d}/trace.json').read_bytes()).hexdigest() for i in range(len(tests))}}
    file=DEST/"protocol.json"
    if file.exists() and json.loads(file.read_text())!=plan:raise ValueError("Shared state protocol changed")
    save_json(file,plan)
    with local_endpoint() as base:
        llm=LanguageModel(base,cache_dir=OUT/"llm-cache")
        for i,q in enumerate(tests):
            state=json.loads((REFERENCE/f"q{i:02d}/trace.json").read_text())
            assert state["query"]==q["query"] and not state["training"]
            for t in (0,5):
                out=DEST/f"q{i:02d}-before-{t+1:02d}.json"
                if out.exists():continue
                step=state["steps"][t]
                ids=[c["id"] for c in step["shortlist"]]
                indices=[advisor.by_id[pid] for pid in ids]
                obs=SimpleNamespace(ids=corpus.ids,titles=corpus.titles,offered=indices,
                      anchors=[advisor.by_id[pid] for pid in step["anchors_before"]],
                      read_ids={advisor.by_id[z["picked"]] for z in state["steps"][:t]})
                evidence=state["evidence"][:step["bank_size_before"]]
                kind=step["selection"]["title_assessment"]
                assert kind in ("direct","bridge") and all(e["paper_id"] in {corpus.ids[n] for n in obs.read_ids} for e in evidence)
                decisions={}
                for arm in ARMS:
                    screen=ContextScreen(SavedScreen(llm,kind),obs,advisor,arm,20)
                    screen.evidence=evidence
                    screen.screen(q["query"],step["gap"],[corpus.titles[n] for n in indices])
                    decisions[arm]=screen.decisions[0]
                grades={}
                for n in indices:
                    grades[corpus.ids[n]]=review(llm,q["query"],step["gap"],evidence,corpus.titles[n],corpus.abstracts[n])
                save_json(out,{"query_index":i,"query":q["query"],"family":q["family"],"step":t,"gap":step["gap"],
                    "prior_evidence_ids":[e["evidence_id"] for e in evidence],"slate":ids,"decisions":decisions,"grades":grades})
                print(out.name,flush=True)
    files=sorted(DEST.glob("q*-before-*.json"))
    if len(files)!=40:raise ValueError("Expected 40 shared states")
    totals=defaultdict(list)
    counts={}
    reviews=[];key=[]
    for file in files:
        s=json.loads(file.read_text())
        for arm,d in s["decisions"].items():
            g=s["grades"][d["selected"]]["grade"]
            totals[arm].append((s["family"],int(g==2)))
            rec=counts.setdefault(arm,dict(states=0,direct=0,alternatives=0,overrides=0))
            rec["states"]+=1;rec["direct"]+=int(g==2)
            if len(s["slate"])>1 and d["embedding_top"] is not None:
                rec["alternatives"]+=1;rec["overrides"]+=d["selected"]!=d["embedding_top"]
        state=json.loads((REFERENCE/f"q{s['query_index']:02d}/trace.json").read_text())
        for pid in s["slate"]:
            uid=f"next-{s['query_index']}-{s['step']}-{pid}"
            n=advisor.by_id[pid]
            reviews.append({"id":uid,"query":s["query"],"gap":s["gap"],"prior_evidence":llm.bank(state["evidence"][:len(s["prior_evidence_ids"])]),"title":corpus.titles[n],"abstract":corpus.abstracts[n],"grade_0_1_2":None})
            key.append({"id":uid,"family":s["family"],"query_index":s["query_index"],"step":s["step"],
                        "nominations":[{"arm":a,"rank":1} for a,d in s["decisions"].items() if d["selected"]==pid]})
    paired=[]
    for m in METHODS:
        dif=defaultdict(list)
        for (f,a),(h,b) in zip(totals['context-'+m],totals['copy-'+m],strict=True):
            assert f==h
            dif[f].append(a-b)
        values=[float(np.mean(v)) for v in dif.values()]
        paired.append(dict(method=m,delta=float(np.mean(values)),ci95=interval(values,np.random.default_rng(0))))
    save_json(DEST/"results.json",{"states":40,"questions":20,"families":10,"candidate_grades":len(reviews),
                                  "arms":counts,"paired_context_minus_copy":paired})
    save_json(DEST/"next-read-review.json",reviews)
    save_json(DEST/"review-key.json",key)


if __name__=="__main__": main()
