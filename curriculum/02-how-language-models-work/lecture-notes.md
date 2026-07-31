# Lecture Notes: How Language Models Work

## Introduction

Explain the main components and failure modes of language-model applications without requiring advanced mathematics.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Tokens and context

Language models process token sequences within a finite context. The context may include instructions, user content, retrieved documents, tool results and conversation history.

## Instructions and structured output

Clear instructions and schemas can improve consistency, but they do not guarantee truth or safe behaviour.

## Retrieval

Retrieval-augmented generation supplies selected source material at inference time. Its quality depends on source quality, chunking, ranking, permissions and conflict handling.

## Tools

Tool use lets a model request deterministic actions such as database queries or calculations. The application must still validate inputs, permissions and outputs.

## Failure modes

Typical failures include fabricated facts, missing context, prompt injection, overconfident language, stale knowledge and inconsistent formatting.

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

- A longer prompt is always better.
- Retrieval eliminates hallucinations.
- Tool use makes a model autonomous and trustworthy.

## Summary

The value of this lecture is not the template alone. It is the discipline of connecting
the business problem, available evidence, technical design, risk and ownership.
