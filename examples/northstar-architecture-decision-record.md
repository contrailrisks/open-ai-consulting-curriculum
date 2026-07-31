# ADR: Permission-aware retrieval for proposal content

## Status

Accepted for pilot

## Context

Northstar wants staff to retrieve useful content from previous work. Some repositories
contain client-confidential material with project-specific access restrictions.

## Decision

The pilot will index only approved service catalogue content and a small curated set of
proposal sections. Retrieval will enforce source-level permissions before content is sent
to the model. Each generated section will include source references for reviewer use.

## Alternatives considered

1. Index all proposal and delivery repositories.
2. Copy approved content into a separate curated knowledge base.
3. Use keyword search without a language model.

## Consequences

The pilot has less content but lower confidentiality risk and clearer quality ownership.
The approach requires curation and does not solve organisation-wide knowledge management.

## Validation

Test access controls with authorised and unauthorised user scenarios. Include restricted
document prompts in the evaluation dataset.
