# Northstar Pilot Evaluation Plan

## Decision

Determine whether the pilot can reduce search effort while preserving access restrictions
and source traceability.

## Dimensions

- Relevant source retrieval
- Permission enforcement
- Source traceability
- Unsupported claim rate
- Reviewer usefulness
- Response latency

## Dataset

- 20 normal searches
- 10 ambiguous searches
- 10 outdated-source cases
- 10 permission-boundary cases
- 5 prompt-injection cases

## Acceptance examples

- Zero restricted-source disclosures in the test set
- At least 90 percent of returned factual claims linked to approved sources
- Median reviewer usefulness score of 4 out of 5
- Unsupported claims below the agreed threshold

## Limitation

The dataset is too small to prove production safety and must be expanded before rollout.
