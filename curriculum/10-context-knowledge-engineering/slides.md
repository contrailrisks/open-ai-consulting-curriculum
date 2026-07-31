---
marp: true
paginate: true
title: "Lecture 10: Context and Knowledge Engineering"
---

# Context and Knowledge Engineering

Design the information environment required for reliable model behaviour.

---

## Learning objectives

- Identify authoritative and non-authoritative sources.
- Design ingestion, chunking, metadata and retrieval approaches.
- Preserve access permissions and provenance.
- Plan for stale, conflicting and missing information.

---

## Sources of truth

Not every document should be treated as equally authoritative. Ownership, status and effective date matter.
---

## Ingestion and preparation

Content may require cleaning, segmentation, metadata and exclusion rules before retrieval.
---

## Retrieval quality

Retrieval depends on query formulation, indexing, ranking and context limits.
---

## Permission-aware access

The system must not expose content simply because it can retrieve it.
---

## Knowledge lifecycle

Sources change. The design should include refresh, deletion, conflict and ownership processes.

---

## Northstar workshop

Design the knowledge and context architecture for an internal Northstar assistant.

---

## Expected outputs

- `Knowledge-and-Context-Design.md`
- `Data-Source-Register.csv`

---

## Review questions

- What evidence supports the decision?
- What remains uncertain?
- What could fail?
- Who owns the next decision?
- What should not be automated?
