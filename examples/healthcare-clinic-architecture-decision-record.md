# ADR: Scope and escalation boundary for the message triage assistant

## Status

Accepted for pilot

## Context

The duty nurse queue is currently worked in roughly arrival order, and staff report that
urgent-sounding messages sometimes sit behind routine ones. During prototype testing, a
message describing chest tightness and shortness of breath was summarised as "routine
follow-up" and placed in the low-priority queue. A duty nurse has separately stated she
will not act on any AI-suggested priority unless she reads the original message in full.
The clinic's constraints require that AI never provide triage, diagnosis or treatment
advice without qualified human review, and that a clinician or trained triage nurse
remain able to review and override any suggested priority before a response reaches a
patient.

## Decision

The assistant will always display the original patient message alongside any suggested
priority and summary; a summary is never shown on its own. All messages remain in a
single reviewed queue, sorted by suggested priority, not filtered by it — a message
scored low priority still appears and is still reviewed by a human. No message is
auto-closed, auto-routed on a fixed reply timer, or auto-responded to without human
sign-off. A designated duty nurse or clinician confirms or overrides the suggested
priority, and that decision is logged for the audit trail the Patient Safety Lead has
asked for.

## Alternatives considered

1. Full auto-triage, where the model assigns a final priority and routes the message
   without human review.
2. Summary-only display, without showing the original message text.
3. A filtered queue that only surfaces messages the model flags as urgent to nurses.

## Consequences

Reviewing the summary and the original message together is slower per message than
trusting a summary alone; staff have already reported this trade-off costing them time
on a related tool. The pilot must track whether the review step produces a net time
benefit or becomes shelfware. Keeping every message in one sorted, unfiltered queue
preserves safety but limits the phase-one benefit to better ordering rather than reduced
review volume.

## Validation

Include ambiguous-symptom cases modelled on the chest-tightness example in the
evaluation dataset, and measure the false-negative escalation rate specifically, not
just overall suggestion accuracy. Confirm in testing that no message is ever hidden from
human view regardless of its suggested priority. Confirm the audit log captures both the
AI suggestion and the human decision for every message the tool touches.
