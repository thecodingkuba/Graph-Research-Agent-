# Which index structures speed up similarity search, and what happens to recall and memory?

## Findings

“In this paper, we introduce a novel relational partitioning schema for RDF data called ExtVP that uses a semi-join based preprocessing, akin to the concept of Join Indices in relational databases, to efficiently minimize query input size regardless of its pattern shape and diameter.” [W2250093878](https://openalex.org/W2250093878)

## Open questions

- What is the impact of ExtVP on the recall and memory usage in similarity search?
- Are there other index structures besides ExtVP that can further improve the efficiency of similarity search?

## Source excerpts

**1. [S2RDF: RDF querying with SPARQL on spark](https://openalex.org/W2250093878)**

> In this paper, we introduce a novel relational partitioning schema for RDF data called ExtVP that uses a semi-join based preprocessing, akin to the concept of Join Indices in relational databases, to efficiently minimize query input size regardless of its pattern shape and diameter.
