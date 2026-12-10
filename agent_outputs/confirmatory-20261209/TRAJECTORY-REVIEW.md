# Reading paths and evidence

Sixteen question IDs were chosen by a fixed hash before viewing adaptive outcomes. For each, both paths were inspected with the policy names hidden, including the first three titles, leading passages from the opened papers, and findings the evidence-first writer released. The full trace supplied the labeled source's position. The observations below are an assistant's qualitative inspection. The numerical study uses the same frozen grader on every case.

| Question | First labeled paper, ranked / wide PPO | What the paths and passages show |
|---|---:|---|
| L420 · story comprehension | — / — | Both found reading-comprehension datasets. The released narrative-reasoning passage leaves the requirement for long prior story context unresolved. One indexed excerpt contained a bibliography entry. |
| L512 · sequential solver tuning | 1 / 1 | Both opened the solver-parameter paper immediately. Later titles drifted into general sequential learning. Neither writer released a guarantee. |
| L572 · instruction tuning with experts | 1 / 1 | Both started with the directly relevant paper on mixture-of-experts instruction tuning. Neither released a finding, even though its identity answered the publication-discovery part of the question. |
| L293 · robust multibit watermarks | 1 / 1 | Both found the paper and released a relevant method passage. Only one of eight ranked reads and two of eight PPO reads passed the navigation check. |
| L248 · domain-specific pretraining | 7 / — | The ranked path reached MentalBERT. Wide PPO found related detection studies. Neither released a finding identifying a match for the pretraining requirement. |
| L435 · distillation capacity gaps | 1 / 1 | Both opened the capacity-gap paper first and selected a student-capacity passage. Neither established historical priority. |
| L156 · annotator attributes | 8 / 4 | Wide PPO reached the labeled source four reads earlier. Both surfaced its study of annotator identities and beliefs. Neither released a finding. |
| L537 · uncertainty in treatment effects | 1 / 1 | Both found the controlled differential equations paper. The leading passage motivates uncertainty estimation, leaving the requested comparison with baselines unresolved. |
| L387 · text anomaly detection | 2 / 1 | Both found the paper on multilevel distillation for text out-of-distribution detection. All titles were judged plausible. Neither writer released a finding. |
| L325 · sentence embeddings | 6 / 3 | Wide PPO found the labeled paper earlier. The ranked path released a comparative DiffCSE result, while the wide path withheld its findings. |
| L265 · bias in fact checking | 7 / — | The wide path released a general passage about bias in pretrained language models. It does not establish the proposed mechanism in fact checking. The ranked path included an empty title. |
| L549 · arithmetic output ordering | — / 2 | Wide PPO reached the labeled paper on its second read. The displayed candidate passages emphasized neighboring topics and neither path released the requested result. |
| L008 · semantic-role-labeling evaluation | 1 / 2 | Both opened the labeled source. The retrieved passages discuss scoring scripts and shared-task evaluation, but neither writer released a finding about the requested metrics. |
| L308 · attention-score transmission | — / — | Both explored multi-head attention variants. Neither located the labeled source or released a finding about the specified mechanism. |
| L181 · hierarchical news recommendation | 1 / 1 | Both opened HieRec first. The ranked run released an exact passage on hierarchical interest matching. The PPO grader wrapped the same 340-character finding's witness in quotation marks and rejected it. This triggered the independent repeat-grading panel and a separately evaluated delimiter fix. |
| L580 · transferring task knowledge | — / — | Both explored parameter-efficient tuning and hypernetworks. Neither found the labeled paper or substantiated the requested cross-model transfer. |

A dash means the labeled source was absent from the opened papers. LitSearch identifies particular source papers, so an unlabeled paper can still be scientifically relevant. A verified quotation can also be adjacent to the question, as L265 shows.

The original and alternative evidence banks are recorded separately. The alternative writer scores adjacent sentences from already opened abstracts and keeps one passage per paper, up to three. Its post-reading passages never enter the planner's earlier observations.

## The original persistent-memory query

The public query runner used the user's full persistent-memory prompt on the native 50,000-paper graph, the wide fixed-slate PPO seed 0 checkpoint, the evidence-first writer and an eight-paper budget. This demonstration was outside all scored test panels.

Its first five reads were *Retrieval-Augmented Planning with Contextual Memory*, *RET-LLM*, *Think-in-Memory*, a survey on LLM-agent planning, and *ChatDB*. For seven consecutive reads it used the exact search phrase “downstream usefulness-driven retention strategies in large language models.” The eighth search returned to the full user question after two empty reads. The agent collected eight excerpts. Its grader marked seven of the eight reads plausible and withheld both proposed findings. The run located relevant memory systems and did not establish a learning rule for deciding what to retain or forget. [Reading path and proposed finding checks](memory-query-example.json)

## What changed after sequential PPO training

Three questions gained a labeled source and six lost one. To illustrate both outcomes, one case from each group was selected by the lowest SHA-256 hash of `audit-online-change-224|` followed by the question ID.

- **L498, event causality.** Both paths opened papers about Abstract Meaning Representation and event extraction. The trained policy reached *Semantic Structure Enhanced Event Causality Identification* on its eighth read. The starting policy missed it.
- **L436, numerical reasoning.** The two policies opened the same first two papers and swapped reads three and four. The starting policy reached *FERMAT: An Alternative to Accuracy for Numerical Reasoning* at read eight. The trained policy missed it.

Neither policy produced a source-grounded answer on either example. The two examples show how a change near the end of the reading budget can flip the retrieval outcome. [All 236 paired outcomes](online-per-query.json)
