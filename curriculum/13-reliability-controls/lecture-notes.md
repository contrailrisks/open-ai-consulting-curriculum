# Lecture Notes: Reliability and Controls

## Introduction

Turn prototype lessons into reliable design requirements.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Failure-mode analysis

Ask how the system can fail, how the failure is detected and what impact follows.

## Validation and guardrails

Controls may include schema validation, source checks, allowlists, thresholds, policy checks and human approval.

## Abstention and fallback

A safe system may decline, ask for clarification, route to a human or use a conventional process.

## Observability

Logs, traces, metrics and evaluation results should support diagnosis without exposing unnecessary data.

## Operational ownership

Every control needs an owner, trigger, response and review cycle.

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

- Guardrails are only prompts.
- High average accuracy means failures are acceptable.
- More logging is always safer.

## Summary

The value of this lecture is not the template alone. It is the discipline of connecting
the business problem, available evidence, technical design, risk and ownership.
