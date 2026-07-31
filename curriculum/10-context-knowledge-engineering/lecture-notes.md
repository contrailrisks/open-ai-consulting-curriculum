# Lecture Notes: Context and Knowledge Engineering

## Introduction

Design the information environment required for reliable model behaviour.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Sources of truth

Not every document should be treated as equally authoritative. Ownership, status and effective date matter.

## Ingestion and preparation

Content may require cleaning, segmentation, metadata and exclusion rules before retrieval.

## Retrieval quality

Retrieval depends on query formulation, indexing, ranking and context limits.

## Permission-aware access

The system must not expose content simply because it can retrieve it.

## Knowledge lifecycle

Sources change. The design should include refresh, deletion, conflict and ownership processes.

## Applying the ideas to Northstar

When working on the Northstar case:

1. Start with the evidence supplied in the case pack.
2. Mark assumptions clearly.
3. Avoid inventing data simply to complete a template.
4. Record open questions.
5. Prefer the simplest intervention that can achieve the intended outcome.
6. Consider the people who operate, review and are affected by the system.
7. Explain how the decision could be revised if new evidence appears.

## Questions for reflection

- What could make the recommendation wrong?
- Which stakeholder has the most relevant missing information?
- Which part of the design is deterministic and which part is probabilistic?
- How would the decision change in a more regulated or higher-impact context?
- What evidence would justify moving to the next stage?

## Common misconceptions

- All company documents belong in one index.
- Vector search automatically identifies truth.
- Citations prove that an answer is correct.

## Summary

The value of this lecture is not the template alone. It is the discipline of connecting
the business problem, available evidence, technical design, risk and ownership.
