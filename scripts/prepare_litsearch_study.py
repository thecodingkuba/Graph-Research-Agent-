"""Cache pinned LitSearch metadata and in-corpus citation edges for the replication."""

from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import os
from huggingface_hub import HfFileSystem
import pyarrow as pa
import pyarrow.parquet as pq

REVISION = "9573fb284a1026c998df47024b888a163f0f0e25"
CACHE = Path.home() / ".cache/graph-research-agent/litsearch-9573fb2"


def download(part):
    group, i, n = part
    out = CACHE / f"{group}-{i}.parquet"
    if out.exists():
        return
    remote = f"datasets/princeton-nlp/LitSearch@{REVISION}/{group}/full-{i:05}-of-{n:05}.parquet"
    columns = {
        "corpus_clean": ["corpusid", "title", "abstract"],
        "corpus_s2orc": ["corpusid", "year", "content.annotations.bibentry"],
    }[group]
    with HfFileSystem().open(remote, "rb", block_size=256 * 1024) as handle:
        tab = pq.ParquetFile(handle).read(columns=columns)
    if group == "corpus_s2orc":
        rows = []
        for r in tab.to_pylist():
            ann = (r.get("content") or {}).get("annotations") or {}
            refs = {
                int(ref["attributes"]["matched_paper_id"])
                for ref in json.loads(ann.get("bibentry") or "[]")
                if (ref.get("attributes") or {}).get("matched_paper_id")
            }
            rows.append(dict(corpusid=r["corpusid"], year=r["year"], references=sorted(refs)))
        tab = pa.Table.from_pylist(rows)
    tmp = out.with_suffix(f".{os.getpid()}.tmp")
    pq.write_table(tab, tmp)
    tmp.replace(out)
    print(group, i, len(tab), flush=True)


def main():
    CACHE.mkdir(exist_ok=True, parents=True)
    query = CACHE / "query.parquet"
    if not query.is_file():
        with HfFileSystem().open(
            f"datasets/princeton-nlp/LitSearch@{REVISION}/query/full-00000-of-00001.parquet", "rb"
        ) as src:
            query.write_bytes(src.read())
    with ThreadPoolExecutor(max_workers=6) as pool:
        list(
            pool.map(
                download,
                [
                    (group, i, n)
                    for group, n in [("corpus_clean", 6), ("corpus_s2orc", 8)]
                    for i in range(n)
                ],
            )
        )


if __name__ == "__main__":
    main()
