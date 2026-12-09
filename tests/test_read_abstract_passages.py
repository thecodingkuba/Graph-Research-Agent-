from hashlib import sha256

import pandas as pd

from scripts.review_read_abstracts import passage_queue


def test_review_queue_only_uses_opened_papers_and_preserves_offsets():
    papers = pd.DataFrame(
        [
            {"id": name, "title": name, "abstract": "  Opening.\nSecond.  Third. "}
            for name in ("A", "B", "unread")
        ]
    ).set_index("id")
    trace = {
        "query": "scientific question",
        "steps": [{"picked": name, "title": name, "step": i} for i, name in enumerate(("A", "B", "A"), 1)],
    }

    class Ranker:
        def scores(self, query, texts):
            assert query == trace["query"]
            assert not any("unread" in t for t in texts)
            return [int("Second.  Third." in text) for text in texts]

    result = passage_queue(trace, papers, Ranker())
    assert result["unique_abstracts_read"] == 2
    queue = result["passages_for_review"]
    assert [item["paper_id"] for item in queue] == ["A", "B"]
    for item in queue:
        abstract = papers.loc[item["paper_id"], "abstract"]
        assert item["excerpt"] == abstract[item["start"] : item["end"]] == "Second.  Third."
        assert item["abstract_sha256"] == sha256(abstract.encode()).hexdigest()
