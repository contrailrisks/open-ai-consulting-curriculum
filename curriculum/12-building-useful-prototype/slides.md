---
marp: true
paginate: true
title: "Lecture 12: Building a Useful Prototype"
---

# Building a Useful Prototype

Build a narrow prototype that tests the most important assumptions.

---

## Learning objectives

- Define prototype questions and success conditions.
- Select a minimal architecture and implementation approach.
- Use structured output, validation and error handling.
- Document limitations and production gaps.

---

## Prototype purpose

A prototype should test specific business, data, workflow or usability assumptions.
---

## Minimal implementation

Use the smallest implementation that can produce evidence about those assumptions.
---

## Integration

Even a prototype should make data sources, credentials and external dependencies visible.
---

## Validation

Structured outputs and deterministic checks reduce ambiguity and enable evaluation.
---

## Production gap

Document what remains missing in security, resilience, monitoring, support and governance.

---

## Northstar workshop

Build a small prototype for one Northstar workflow using code or low-code tools.

---

## Expected outputs

- `prototype/`
- `Prototype-README.md`
- `Known-Limitations.md`

---

## Review questions

- What evidence supports the decision?
- What remains uncertain?
- What could fail?
- Who owns the next decision?
- What should not be automated?
