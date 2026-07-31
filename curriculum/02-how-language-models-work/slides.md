---
marp: true
paginate: true
title: "Lecture 2: How Language Models Work"
---

# How Language Models Work

Explain the main components and failure modes of language-model applications without requiring advanced mathematics.

---

## Learning objectives

- Explain tokens, context and model output at a practical level.
- Distinguish instructions, retrieved context, tools and memory.
- Identify common causes of unsupported or inconsistent output.
- Compare prompt-only, retrieval-supported and tool-enabled designs.

---

## Tokens and context

Language models process token sequences within a finite context. The context may include instructions, user content, retrieved documents, tool results and conversation history.
---

## Instructions and structured output

Clear instructions and schemas can improve consistency, but they do not guarantee truth or safe behaviour.
---

## Retrieval

Retrieval-augmented generation supplies selected source material at inference time. Its quality depends on source quality, chunking, ranking, permissions and conflict handling.
---

## Tools

Tool use lets a model request deterministic actions such as database queries or calculations. The application must still validate inputs, permissions and outputs.
---

## Failure modes

Typical failures include fabricated facts, missing context, prompt injection, overconfident language, stale knowledge and inconsistent formatting.

---

## Northstar workshop

Design the same task as a prompt-only workflow, a retrieval-supported workflow and a tool-enabled workflow.

---

## Expected outputs

- `LLM-Interaction-Patterns.md`

---

## Review questions

- What evidence supports the decision?
- What remains uncertain?
- What could fail?
- Who owns the next decision?
- What should not be automated?
