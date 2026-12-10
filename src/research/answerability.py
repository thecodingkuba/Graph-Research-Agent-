"""Estimate whether a cited source contains an extractable answer to the question."""

import threading
from functools import lru_cache

import torch

MODEL_ID = "deepset/roberta-base-squad2"
REVISION = "adc3b06f79f797d1c575d5479d6f5efe54a9e3b4"


class Answerability:
    def __init__(self, path):
        from transformers import AutoModelForQuestionAnswering, AutoTokenizer

        self.tokenizer = AutoTokenizer.from_pretrained(path, local_files_only=True)
        self.model = AutoModelForQuestionAnswering.from_pretrained(path, local_files_only=True).eval()
        self.lock = threading.Lock()

    @lru_cache(maxsize=8192)
    def extract(self, question, source):
        if not source.strip():
            return {"span": "", "margin": None}
        with self.lock, torch.inference_mode():
            query_ids = self.tokenizer.encode(question, add_special_tokens=False)
            if len(query_ids) > 96:
                question = self.tokenizer.decode(query_ids[:96], skip_special_tokens=True)
            batch = self.tokenizer(
                question,
                source,
                return_tensors="pt",
                return_offsets_mapping=True,
                return_overflowing_tokens=True,
                stride=64,
                padding=True,
                truncation="only_second",
                max_length=384,
            )
            offsets = batch.pop("offset_mapping")
            batch.pop("overflow_to_sample_mapping")
            out = self.model(**batch)
            best = {"span": "", "margin": None}
            for row in range(len(out.start_logits)):
                ids = [i for i, segment in enumerate(batch.sequence_ids(row)) if segment == 1]
                if not ids:
                    continue
                left, right = out.start_logits[row], out.end_logits[row]
                positions = torch.tensor(ids)
                scores = left[positions, None] + right[positions][None, :]
                length = positions[None, :] - positions[:, None]
                scores.masked_fill_((length < 0) | (length >= 30), float("-inf"))
                a, b = divmod(int(scores.argmax()), len(ids))
                # RoBERTa's CLS token is the first token of each question/context pair.
                margin = float(scores[a, b] - left[0] - right[0])
                if best["margin"] is None or margin > best["margin"]:
                    start = int(offsets[row, ids[a], 0])
                    end = int(offsets[row, ids[b], 1])
                    best = {"span": source[start:end], "margin": margin}
            return best


@lru_cache(maxsize=1)
def load_answerability(path):
    return Answerability(path)
