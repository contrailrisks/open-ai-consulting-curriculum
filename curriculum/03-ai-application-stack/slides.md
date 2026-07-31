---
marp: true
paginate: true
title: "Lecture 3: The AI Application Stack"
---

# The AI Application Stack

Move from model-centric thinking to complete application architecture.

---

## Learning objectives

- Identify the major components of an AI-enabled application.
- Map processing, storage, trust boundaries and data flows.
- Explain where human decisions and deterministic controls belong.
- Identify operational dependencies and failure points.

---

## Application layers

A production AI application includes interfaces, identity, orchestration, models, data, integrations, controls, monitoring and operations.
---

## Data flows

Consultants should trace what data enters the system, where it is transformed, where it is stored and who can access it.
---

## Trust boundaries

Trust changes when data crosses organisations, cloud services, regions, user roles or security zones.
---

## Human decision points

Human approval is a designed control, not an informal promise. Its timing, authority and evidence should be explicit.
---

## Operational dependencies

Availability, latency, model changes, quotas and vendor outages can affect the business process.

---

## Northstar workshop

Create a logical architecture and data-flow diagram for an AI-assisted business workflow.

---

## Expected outputs

- `AI-Application-Architecture.drawio`
- `Data-Flow-Notes.md`

---

## Review questions

- What evidence supports the decision?
- What remains uncertain?
- What could fail?
- Who owns the next decision?
- What should not be automated?
