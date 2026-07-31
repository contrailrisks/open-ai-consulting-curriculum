# Lecture Notes: Building a Useful Prototype

## Introduction

Build a narrow prototype that tests the most important assumptions.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Prototype purpose

A prototype should test specific business, data, workflow or usability assumptions.

## Minimal implementation

Use the smallest implementation that can produce evidence about those assumptions.

## Integration

Even a prototype should make data sources, credentials and external dependencies visible.

## Validation

Structured outputs and deterministic checks reduce ambiguity and enable evaluation.

## Production gap

Document what remains missing in security, resilience, monitoring, support and governance.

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

- A polished interface proves business value.
- Prototype shortcuts can remain undocumented.
- Using a large model compensates for weak workflow design.

## Summary

The value of this lecture is not the template alone. It is the discipline of connecting
the business problem, available evidence, technical design, risk and ownership.
