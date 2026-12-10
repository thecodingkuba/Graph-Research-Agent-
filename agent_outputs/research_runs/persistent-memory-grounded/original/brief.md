# Discover novel approaches to improving persistent memory in LLM agents. Focus on learning which information to retain or forget based on downstream usefulness. Explore reinforcement learning, cognitive science, and database systems. Prioritize methods that do not require retraining the base LLM.

## Findings

“In this paper, we propose RET-LLM a novel framework that equips LLMs with a general write-read memory unit, allowing them to extract, store, and recall knowledge from the text as needed for task performance.” [W4378509422](https://openalex.org/W4378509422)

“We propose an alternative approach which instead treats the LLM as an interactive agent, allowing it to decide how to read the text via iterative prompting.” [W4387559611](https://openalex.org/W4387559611)

## Research directions

Compare Interactive Reading with Baseline Approaches, measuring Improved performance on long-text question answering tasks. [W4387559611](https://openalex.org/W4387559611)

Compare Retrieval-Augmented Planning with Contextual Memory, measuring Enhanced planning capabilities. [W4391631574](https://openalex.org/W4391631574)

## Open questions

- What are the specific mechanisms by which Interactive Reading improves performance?
- How does the RAP framework compare to other methods in terms of adaptability to different tasks?

## Source excerpts

**1. [RET-LLM: Towards a General Read-Write Memory for Large Language Models](https://openalex.org/W4378509422)**

> In this paper, we propose RET-LLM a novel framework that equips LLMs with a general write-read memory unit, allowing them to extract, store, and recall knowledge from the text as needed for task performance.

**2. [RET-LLM: Towards a General Read-Write Memory for Large Language Models](https://openalex.org/W4378509422)**

> Inspired by Davidsonian semantics theory, we extract and save knowledge in the form of triplets.

**3. [Walking Down the Memory Maze: Beyond Context Limit through Interactive Reading](https://openalex.org/W4387559611)**

> We propose an alternative approach which instead treats the LLM as an interactive agent, allowing it to decide how to read the text via iterative prompting.

**4. [Walking Down the Memory Maze: Beyond Context Limit through Interactive Reading](https://openalex.org/W4387559611)**

> On long-text question answering tasks our method outperforms baseline approaches that use long context windows, recurrence, and retrieval.

**5. [Think-in-Memory: Recalling and Post-thinking Enable LLMs with Long-Term Memory](https://openalex.org/W4388748032)**

> On the contrary, humans can keep thoughts in the memory and recall them without repeated reasoning.

**6. [Think-in-Memory: Recalling and Post-thinking Enable LLMs with Long-Term Memory](https://openalex.org/W4388748032)**

> Thus, TiM can eliminate the issue of repeated reasoning by saving the post-thinking thoughts as the history.

**7. [RAP: Retrieval-Augmented Planning with Contextual Memory for Multimodal LLM Agents](https://openalex.org/W4391631574)**

> Addressing this, we propose Retrieval-Augmented Planning (RAP) framework, designed to dynamically leverage past experiences corresponding to the current situation and context, thereby enhancing agents' planning capabilities.

**8. [RAP: Retrieval-Augmented Planning with Contextual Memory for Multimodal LLM Agents](https://openalex.org/W4391631574)**

> RAP distinguishes itself by being versatile: it excels in both text-only and multimodal environments, making it suitable for a wide range of tasks.
