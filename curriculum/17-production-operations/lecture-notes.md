# Lecture Notes: Production Operations

## Introduction

Define how the system will be operated, monitored, changed and retired.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Production readiness

Readiness covers functionality, security, privacy, resilience, evaluation, ownership, documentation and support.

## Monitoring

Monitor service health, cost, usage, errors, evaluation outcomes and control events.

## Change management

Model, prompt, data and workflow changes should be versioned, tested, approved and reversible.

## Incident management

The operating model should define detection, containment, communication, evidence and recovery.

## Lifecycle and exit

Plan replacement, migration, vendor failure, data deletion and decommissioning.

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

- The application team owns every risk.
- Monitoring model latency is sufficient.
- A managed service transfers accountability.

## Summary

The value of this lecture is not the template alone. It is the discipline of connecting
the business problem, available evidence, technical design, risk and ownership.
