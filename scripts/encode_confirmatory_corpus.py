"""Encode the new transfer corpus and the fixed query manifests on one bounded GPU."""

import json, sys, sysconfig
from pathlib import Path

try:
    import modal
except ImportError:
    sys.path.append(
        sysconfig.get_path("purelib", vars={"base": sys.base_prefix, "platbase": sys.base_prefix})
    )
    import modal
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "agent_outputs/confirmatory-20261209"
RUN = ROOT / "runs/confirmatory-20261209"
volume = modal.Volume.from_name("graph-agent-20261209-inputs")
app = modal.App("research-confirmatory-encoder")
image = (
    modal.Image.from_registry("pytorch/pytorch:2.6.0-cuda12.4-cudnn9-runtime")
    .pip_install("transformers==4.51.3", "pyarrow==19.0.1", "numpy==1.26.4")
    .env({"HF_HUB_OFFLINE": "1", "TOKENIZERS_PARALLELISM": "false"})
)


@app.function(
    image=image,
    gpu="L40S",
    cpu=(2, 2),
    memory=(8192, 16384),
    volumes={"/input": volume},
    max_containers=1,
    timeout=840,
    retries=0,
    scaledown_window=2,
)
def encode():
    import torch, numpy as np
    import pyarrow.parquet as pq
    from transformers import AutoModel, AutoTokenizer

    torch.set_num_threads(2)
    p = Path("/input/confirm")
    rows = pq.read_table(p / "papers.parquet", columns=["title", "abstract"]).to_pylist()
    model = AutoModel.from_pretrained("/input/scibert").eval().to("cuda", torch.float16)
    tok = AutoTokenizer.from_pretrained("/input/scibert")
    papers = [
        r["title"] + (" " if r["title"].endswith((".", "?", "!")) else ". ") + (r["abstract"] or "")
        for r in rows
    ]
    queries = json.loads((p / "encode-queries.json").read_text())
    with torch.inference_mode():
        for name, texts in [("papers", papers), ("queries", queries)]:
            result = np.empty((len(texts), 768), dtype=np.float16)
            order = sorted(range(len(texts)), key=lambda j: len(texts[j]))
            for start in range(0, len(order), 48):
                ii = order[start : start + 48]
                b = tok(
                    [texts[i] for i in ii],
                    padding=True,
                    truncation=True,
                    max_length=512,
                    return_tensors="pt",
                ).to("cuda")
                h = model(**b).last_hidden_state.float()
                mask = b["attention_mask"].unsqueeze(-1)
                result[ii] = ((h * mask).sum(1) / mask.sum(1)).cpu().numpy()
            assert np.isfinite(result).all()
            np.save(p / (name + "-vectors.npy"), result)
            volume.commit()
    return {"papers": len(papers), "queries": len(queries), "gpu": torch.cuda.get_device_name()}


def main():
    rfile = OUT / "encoder-receipt.json"
    if not rfile.exists():
        qs = [
            r["query"]
            for f in ("native-source-queries.json", "external-queries.json")
            for r in json.loads((OUT / f).read_text())
        ]
        assert len(set(qs)) == len(qs)
        qpath = RUN / "encode-queries.json"
        qpath.write_text(json.dumps(qs))
        with volume.batch_upload(force=True) as up:
            up.put_file(RUN / "litsearch/papers.parquet", "/confirm/papers.parquet")
            up.put_file(qpath, "/confirm/encode-queries.json")
        with app.run(detach=True):
            call = encode.spawn()
            rfile.write_text(json.dumps({"app_id": app.app_id, "call": call.object_id}, indent=2) + "\n")
    call = modal.FunctionCall.from_id(json.loads(rfile.read_text())["call"])
    result = call.get()
    print(result, flush=True)
    for filename in ("queries-vectors.npy", "papers-vectors.npy"):
        with (RUN / filename).open("wb") as fp:
            volume.read_file_into_fileobj("/confirm/" + filename, fp)
    (OUT / "encoding.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
