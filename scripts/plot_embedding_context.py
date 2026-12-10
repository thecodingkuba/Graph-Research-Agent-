"""Plot held-out pass rates and paired differences from a verified completed run."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def plot(root):
    results=json.loads((root/"comparison.json").read_text())
    if not results["complete"]:
        raise ValueError("Cannot plot a final result with incomplete arms")
    rows={r["arm"]:r for r in results["aggregates"] if r["budget"]==20}
    pairs={r["arm"]:r for r in results["paired"] if r["budget"]==20 and r["metric"]=="passed" and r["reference"].startswith("copy-")}
    methods=[("scibert","SciBERT"),("mlp","MLP"),("sage","GraphSAGE"),("gat","GAT"),("deepwalk","DeepWalk"),("joint","All five")]
    fig,(left,right)=plt.subplots(1,2,figsize=(10.6,4.9),gridspec_kw={"width_ratios":[1.13,1]},layout="constrained")
    y=np.arange(len(methods))[::-1]
    for (key,label),yi in zip(methods,y,strict=True):
        a=rows["context-"+key];b=rows["copy-"+key];pair=pairs["context-"+key]
        for offset,color,name,total in [(0.16,"#146c60","Agent uses advice",a["passed"]),(-0.16,"#b76836","Follows top advice",b["passed"])]:
            left.barh(yi+offset,total,0.25,color=color,label=name if key=="scibert" else None)
            left.text(total+0.15,yi+offset,str(total),va="center",fontsize=9)
        low,high=np.array(pair["ci95"])*100
        right.plot([low,high],[yi,yi],color="#52676e",linewidth=2)
        right.plot(pair["delta"]*100,yi,"o",color="#174f53",markersize=6)
    left.set(yticks=y,yticklabels=[x[1] for x in methods],xlabel="Questions passed (out of 20)")
    left.set_xlim(0,max(5,max(r["passed"] for r in rows.values())+2))
    right.axvline(0,ls="--",color="#88989b",lw=1,zorder=0)
    right.set(yticks=y,yticklabels=[],xlabel="Agent minus copy (percentage points)")
    from matplotlib.ticker import MaxNLocator
    left.xaxis.set_major_locator(MaxNLocator(integer=True))
    left.set_title("Cited answers that passed",loc="left",fontweight="bold")
    right.set_title("Paired difference and 95% interval",loc="left",fontweight="bold")
    left.legend(loc="upper center",bbox_to_anchor=(0.55,-0.15),ncols=2,frameon=False,fontsize=8)
    for ax in (left,right):
        ax.set_ylim(-0.65,len(methods)-0.35);ax.spines[["top","right","left"]].set_visible(False)
        ax.tick_params(left=False);ax.set_axisbelow(True);ax.grid(axis="x",alpha=0.15)
    fig.suptitle("Does embedding advice improve the research answer?",fontsize=15,fontweight="bold")
    fig.savefig(root/"results.png",dpi=200)
    plt.close(fig)


if __name__=="__main__":
    plot(Path(__file__).resolve().parents[1]/"agent_outputs/embedding-context-study")
