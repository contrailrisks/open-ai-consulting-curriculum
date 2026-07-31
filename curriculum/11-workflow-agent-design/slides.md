---
marp: true
paginate: true
title: "Lecture 11: Workflow and Agent Design"
---

# Workflow and Agent Design

Design end-to-end workflows with bounded model responsibilities.

---

## Learning objectives

- Decompose a process into triggers, decisions, actions and controls.
- Choose where deterministic code, models and humans decide.
- Define state, retries, timeouts and escalation.
- Avoid unnecessary or unbounded agent complexity.

---

## Workflow decomposition

Start with the business process and identify steps, decisions, data and outcomes.
---

## Code versus model

Deterministic rules should handle requirements that must be exact. Models are useful for interpretation, extraction and judgement under controlled conditions.
---

## State and tools

Tool-enabled workflows need explicit state, permissions, validation and auditability.
---

## Bounded autonomy

The system should have clear action limits, approval points and stop conditions.
---

## Agent selection

Multi-agent patterns should solve a real coordination problem rather than serve as a design fashion.

---

## Northstar workshop

Create an end-to-end workflow specification with explicit human, code and model decisions.

---

## Expected outputs

- `AI-Workflow-Specification.md`
- `Decision-Responsibility-Matrix.csv`

---

## Review questions

- What evidence supports the decision?
- What remains uncertain?
- What could fail?
- Who owns the next decision?
- What should not be automated?
