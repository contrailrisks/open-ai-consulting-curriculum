# Lecture Notes: The AI Application Stack

## Introduction

Move from model-centric thinking to complete application architecture.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Application layers

A production AI application includes interfaces, identity, orchestration, models, data, integrations, controls, monitoring and operations.

## Data flows

Consultants should trace what data enters the system, where it is transformed, where it is stored and who can access it.

## Trust boundaries

Trust changes when data crosses organisations, cloud services, regions, user roles or security zones.

## Human decision points

Human approval is a designed control, not an informal promise. Its timing, authority and evidence should be explicit.

## Operational dependencies

Availability, latency, model changes, quotas and vendor outages can affect the business process.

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

- The model is the whole application.
- A prototype diagram is sufficient for production.
- Cloud services remove the need for ownership.

## Summary

The value of this lecture is not the template alone. It is the discipline of connecting
the business problem, available evidence, technical design, risk and ownership.
