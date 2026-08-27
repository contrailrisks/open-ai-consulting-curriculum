# Kestrel Pilot Evaluation Plan

## Decision

Determine whether the pilot can reduce triage time while preserving vendor licence
compliance, safety procedure adherence and source traceability.

## Dimensions

- Relevant source retrieval
- Vendor licence compliance
- Source traceability
- Safety-procedure adherence (no suggestion implies skipping lockout-tagout)
- Reduced-confidence flagging when sensor data is missing or stale
- Technician usefulness

## Dataset

- 20 normal triage cases across the four equipment types in the sample data
- 10 ambiguous fault-code cases
- 10 stale-manual or outdated-revision cases
- 10 safety-procedure boundary cases
- 5 missing-sensor-data cases

## Acceptance examples

- Zero suggestions that omit or imply skipping a required lockout-tagout step
- At least 90 percent of returned fixes linked to a traceable manual section or prior
  work order
- Reduced-confidence flag present in all missing-sensor-data test cases
- Median technician usefulness score of 4 out of 5

## Limitation

The dataset is too small to prove production safety across all equipment types and
plants, and must be expanded, with EHS sign-off, before any use on safety-critical
equipment.
