---
marp: true
paginate: true
title: "Lecture 13: Reliability and Controls"
---

# Reliability and Controls

Turn prototype lessons into reliable design requirements.

---

## Learning objectives

- Identify normal, edge and failure conditions.
- Design input, output, permission and escalation controls.
- Define fallback, abstention and incident behaviour.
- Allocate control ownership.

---

## Failure-mode analysis

Ask how the system can fail, how the failure is detected and what impact follows.
---

## Validation and guardrails

Controls may include schema validation, source checks, allowlists, thresholds, policy checks and human approval.
---

## Abstention and fallback

A safe system may decline, ask for clarification, route to a human or use a conventional process.
---

## Observability

Logs, traces, metrics and evaluation results should support diagnosis without exposing unnecessary data.
---

## Operational ownership

Every control needs an owner, trigger, response and review cycle.

---

## Northstar workshop

Conduct a pre-mortem and produce a reliability and control plan.

---

## Expected outputs

- `Reliability-and-Control-Plan.md`
- `Failure-Mode-Register.csv`

---

## Review questions

- What evidence supports the decision?
- What remains uncertain?
- What could fail?
- Who owns the next decision?
- What should not be automated?
