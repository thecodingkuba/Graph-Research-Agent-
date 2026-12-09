"""Collect the four fixed query-only follow-ups after the main experiment has stopped."""

import datetime
import json
import subprocess
import threading
import time

import pandas as pd
from run_bounded_research import (
    DEADLINE,
    OUT,
    ROOT,
    app,
    check_inputs,
    evaluate,
    protocol_digest,
    stage_assessment_models,
    weights_for,
)

from src.research.session import save_json


def main():
    if not (OUT / "heldout-results.json").exists():
        raise RuntimeError("Complete the fixed comparison first")
    stop_at = min(DEADLINE, time.time() + 15 * 60)
    if stop_at < time.time() + 120:
        raise RuntimeError("Insufficient time remaining")
    folder = OUT / "reader-check"
    rows = json.loads((folder / "plan.json").read_text())["questions"]
    jobs = [
        {
            "id": f"reader-check/queries/{name}",
            "kind": "evaluate",
            "split": "reader-check",
            "arm": "ranked",
            "rerank": True,
            "seed": 0,
            "update": 0,
            "query": query,
            "family": name,
            "index": i,
            "protocol_sha256": protocol_digest(),
        }
        for i, (name, query) in enumerate(rows)
    ]
    if all((OUT / job["id"] / "assessment.json").exists() for job in jobs):
        return
    papers = pd.read_parquet(ROOT / "data/processed_50k/papers.parquet", columns=["openalex_id", "abstract"])
    abstracts = dict(zip(papers.openalex_id, papers.abstract, strict=True))
    pinned = stage_assessment_models()
    with app.run():
        started = datetime.datetime.now(datetime.UTC).isoformat()
        receipt = {"app_id": app.app_id, "started_utc": started, "cutoff_unix": stop_at}
        save_json(folder / "allocation.json", receipt)
        timer = threading.Timer(
            max(1, stop_at - time.time()),
            subprocess.run,
            args=(["modal", "app", "stop", "--yes", app.app_id],),
            kwargs={"timeout": 30, "check": False},
        )
        timer.daemon = True
        timer.start()
        try:
            checked = check_inputs.remote(pinned)
            if checked["papers"] != 50000 or checked["protocol_sha256"] != protocol_digest():
                raise ValueError("Frozen inputs do not match")
            evaluate(jobs, weights_for(4), abstracts)
            receipt["completed_utc"] = datetime.datetime.now(datetime.UTC).isoformat()
            save_json(folder / "allocation.json", receipt)
        finally:
            timer.cancel()


if __name__ == "__main__":
    main()
