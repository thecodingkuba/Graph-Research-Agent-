"""Recover interrupted local workers and publish verified results when all arms finish."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time
import urllib.request

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"agent_outputs/embedding-context-study"
PYTHON=ROOT/".venv/bin/python"
BASE="http://127.0.0.1:18957"
ENV={**os.environ,"RESEARCH_LLM_URL":BASE+"/v1","RESEARCH_RETRIEVAL":"grounded-v7","HF_HUB_OFFLINE":"1",
     "TOKENIZERS_PARALLELISM":"false","PYTHONUNBUFFERED":"1"}
ARMS="context-joint copy-joint titles context-sage copy-sage context-gat copy-gat context-mlp copy-mlp context-deepwalk copy-deepwalk context-scibert copy-scibert".split()
BASE_ARGS=["scripts/evaluate_research.py","data_examples/research_overnight_20261209.json","--policy","checkpoints/paper-graph-selector.pt","--arms","ppo","gnn","--budgets","5","10","15","20","--out","agent_outputs/embedding-context-study/deployed-comparison","--resume"]
CONTEXT_ARGS=["scripts/run_embedding_context.py","--workers","3","--arms",*ARMS]
DEPLOYED=OUT/"deployed-comparison"


def spawn(args,log):
    with (OUT/log).open("ab") as f:
        p=subprocess.Popen(args,cwd=ROOT,stdout=f,stderr=subprocess.STDOUT,env=ENV)
    return p


def alive(pid):
    if not pid: return False
    try:
        os.kill(pid,0)
        return True
    except ProcessLookupError:
        return False


def status():
    dirs=list((OUT/"test").glob("*/*/done.json"))
    raw=list((OUT/"test").glob("*/*/trace.json"))
    complete_reads=0
    observed_reads=0
    with_choices=0
    overrides=0
    table={}
    for file in raw:
        try: state=json.loads(file.read_text())
        except (ValueError,FileNotFoundError): continue
        session=file.parent
        arm=session.parent.name
        a=table.setdefault(arm, [0,0,0])
        steps=state.get("steps",[])
        a[2]+=len(steps);observed_reads+=len(steps)
        if 'stop_reason' in state: a[1]+=1;complete_reads+=len(steps)
        if (session/"done.json").is_file():a[0]+=1
        if arm.startswith('context-'):
            for s in steps:
                d=s.get("embedding_decision",{})
                if len(d.get("presented_order",[]))>1 and d.get("embedding_top") is not None:
                    with_choices+=1;overrides+=d["selected"]!=d["embedding_top"]
    native=len(list(DEPLOYED.glob("q*/elapsed.json")))
    msg=["# Embedding-context evaluation","",f"Updated {time.strftime('%Y-%m-%d %H:%M:%S %Z')}.",
         "",f"**{len(dirs)}/300 fully graded trajectories.** The 13 embedding comparison arms account for 260 sessions. The deployed paper-vector PPO checkpoint and its standard ranked control add 40 sessions. All use 20 held-out questions and report 5, 10, 15 and 20 reads.",
         "",f"The native deployed harness has completed {native}/40 reading trajectories. Recorded embedding decisions with at least two candidates have overridden their top recommendation {overrides}/{with_choices} times across linkable traces so far. These counts are operational progress.",
         "","| Arm | Fully graded | Reading completed | Reads recorded |","|---|---:|---:|---:|"]
    for arm in [*ARMS,"deployed-ppo","deployed-ranked"]:
        a=table.get(arm,[0,0,0]);msg.append(f"| {arm} | {a[0]}/20 | {a[1]}/20 | {a[2]} |")
    msg+=["","[Frozen experiment protocol](protocol.json) · [Full paper decision logs](test/)"]
    if (OUT/"RESULTS.md").exists():msg.append("[Final comparison](RESULTS.md)")
    temp=OUT/"STATUS.tmp";temp.write_text("\n".join(msg)+"\n");temp.replace(OUT/"STATUS.md")
    return len(dirs)


def ensure_server(pid):
    try:
        with urllib.request.urlopen(BASE+"/health",timeout=4) as r:
            if r.status==200:return pid
    except Exception:
        if alive(pid):return pid
    cache=Path.home()/".cache/graph-research-agent"
    server=spawn([str(cache/"llama-b13093/llama-server"),"-m",str(cache/"qwen.gguf"),
           "--host","127.0.0.1","--port","18957","--alias","research-local","--parallel","4",
           "-c","65536","--cache-ram","0","--threads","3"],"server.log")
    time.sleep(3)
    return server.pid


def main():
    p=argparse.ArgumentParser()
    for name in ("server","context","native"):p.add_argument("--"+name,type=int)
    args=p.parse_args()
    lock=(OUT/"monitor.lock").open("w")
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    lock.write(str(os.getpid()));lock.flush()
    ctx, native, server=args.context,args.native,args.server
    grading=None
    children=[]
    attempts={"context":0,"deployed":0,"report":0}
    while True:
        for child in children:child.poll()
        complete=status()
        if complete==300:
            result=subprocess.run([str(PYTHON),"scripts/summarize_embedding_context.py"],cwd=ROOT,env=ENV)
            if result.returncode:raise RuntimeError("Final comparison verification failed")
            status()
            break
        server=ensure_server(server)
        if not alive(ctx) and len([d for d in (OUT/"test").glob("*/*/done.json") if not d.parents[1].name.startswith("deployed-")])<260:
            if attempts["context"]>=4:raise RuntimeError("Context workers exhausted retries; inspect context-run.log")
            child=spawn([str(PYTHON),"-u",*CONTEXT_ARGS],"context-run.log")
            ctx=child.pid;children.append(child);attempts["context"]+=1
        if not (DEPLOYED/"usage.json").exists() and not alive(native):
            if attempts["deployed"]>=4:raise RuntimeError("Native harness exhausted retries; inspect deployed-run.log")
            child=spawn([str(PYTHON),"-u",*BASE_ARGS],"deployed-run.log")
            native=child.pid;children.append(child);attempts["deployed"]+=1
        if grading is not None and grading.poll() is not None:
            if grading.returncode: attempts["report"]+=1
            grading=None
        # Process the native traces in modest batches once they become available.
        receipts=len(list(DEPLOYED.glob("q*/elapsed.json")))
        graded=sum(1 for _ in (OUT/"test").glob("deployed-*/*/done.json"))
        if grading is None and (receipts-graded>=6 or receipts==40 and graded<40):
            if attempts["report"]>=4:raise RuntimeError("Native scoring exhausted retries; inspect deployed-scores.log")
            grading=spawn([str(PYTHON),"-u","scripts/grade_deployed_context.py","--available-only"],"deployed-scores.log")
        time.sleep(30)
    if alive(server):
        command=subprocess.run(["ps","-p",str(server),"-o","command="],capture_output=True,text=True).stdout
        if "llama-server" in command and "--port 18957" in command:os.kill(server,signal.SIGTERM)


if __name__=="__main__":main()
