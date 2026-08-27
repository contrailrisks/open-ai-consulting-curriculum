# Healthcare Clinic Pilot Evaluation Plan

## Decision

Determine whether the pilot triage assistant reduces the time to review likely-urgent
messages without increasing the rate at which urgent messages are under-flagged, and
whether duty nurses trust it enough to use it.

## Dimensions

- False-negative escalation rate (urgent message suggested as low or routine priority)
- False-positive escalation rate (routine message flagged urgent)
- Original-message availability alongside every summary
- Time to clinician or nurse sign-off per message
- Human override rate and stated reasons
- Audit trail completeness, including messages scored low priority

## Dataset

- 20 normal cases, spread across the categories seen in current volume (urgent-clinical,
  routine-clinical, prescription, administrative)
- 10 ambiguous-language cases, modelled on the chest-tightness and shortness-of-breath
  miscategorisation seen in prototype testing
- 10 near-miss-style cases, modelled on a message with worsening symptoms that was not
  obviously urgent on first read
- 5 cross-channel cases, where a portal message and a faxed referral relate to the same
  patient
- 5 adversarial or edge cases, including very short messages and multiple co-occurring
  symptoms

## Acceptance examples

- Zero false negatives on the ambiguous and near-miss test set; any urgent-clinical case
  suggested as anything less than highest priority is an automatic fail
- An audit log entry for every message regardless of suggested priority
- Median sign-off time per message does not exceed an agreed margin over reading the
  original message alone
- Sampled review confirms nurses consulted the original message, not the summary alone

## Limitation

The 10-row sample of process data cannot establish a baseline false-negative rate. The
dataset above must be purpose-built and reviewed by clinical staff before any acceptance
threshold is treated as evidence the approach is safe enough to pilot further.
