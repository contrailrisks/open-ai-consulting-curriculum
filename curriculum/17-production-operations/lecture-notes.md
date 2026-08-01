# Lecture Notes: Production Operations

## Introduction

Define how the system will be operated, monitored, changed and retired.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Production readiness

Readiness covers functionality, security, privacy, resilience, evaluation, ownership,
documentation and support. A useful test of whether a system is actually production-ready
rather than merely demo-ready: could someone other than the people who built it operate it
for a month using only the documentation. If the answer is no, the system depends on
undocumented knowledge held by its builders, which is itself an operational risk.

## Monitoring

Monitor service health, cost, usage, errors, evaluation outcomes and control events. Cost and
usage are easy to monitor and are often over-weighted for that reason; evaluation outcomes and
control events (how often a guardrail triggered, how often a human overrode a system output)
are harder to instrument but say far more about whether the system is doing its job. A
dashboard full of latency and uptime graphs can look healthy while the system quietly produces
low-quality output nobody is measuring.

## Change management

Model, prompt, data and workflow changes should be versioned, tested, approved and reversible.
The category people most often forget to manage as a change is the underlying data or document
set - a new batch of source documents added to a retrieval index changes system behaviour just
as much as a prompt edit does, but rarely goes through the same review because it does not feel
like "changing the system."

## Incident management

The operating model should define detection, containment, communication, evidence and
recovery. AI incidents have a specific characteristic worth planning for: the failure is often
discovered by someone downstream of where it happened - a client questions a claim in a
proposal days after it was sent - rather than by an internal alert firing in real time. This
means containment and evidence-gathering need to work retrospectively (what else was affected
by the same root cause) as well as in the moment.

## Lifecycle and exit

Plan replacement, migration, vendor failure, data deletion and decommissioning. Exit planning
is usually written once, at the start, and never revisited - which means it is written before
anyone actually knows what data has accumulated in the system, making it close to useless when
actually needed. Treat the exit plan as a living document that gets more concrete over the
system's life, not a one-time compliance artefact.

## Worked example: an incident walkthrough

Consider a proposal draft that goes out with a stale reference to a former client, discovered
by that client two weeks later. Detection here is external, not internal - nothing in the
system flagged it. Containment means answering, quickly, what else might share the same root
cause: were other drafts built from the same source document, and could they have the same
error. Evidence means being able to reconstruct which source the draft pulled from and who
approved it, which depends entirely on whether logging was designed for exactly this scenario
in advance. Recovery is not just an apology to the client - it includes deciding whether the
source document needs to be corrected or removed so the same error cannot recur. Every one of
these steps depends on decisions made at design time, not at incident time.

## Production operations and audit obligations

As with reliability controls, operational logging built for genuine diagnostic reasons -
knowing what changed, when, and who approved it - tends to satisfy the human-oversight and
record-keeping expectations found in frameworks like the EU AI Act for higher-risk systems.
Treating change management and incident records as compliance evidence from the start, rather
than reconstructing them after an audit request, is a cheaper design choice and one worth
raising early with a client's risk or legal function.

## Applying the ideas to Northstar

Event inject 7 - a proposal with an old client name nearly sent externally - is the module's
central case for incident management: work through it using the walkthrough above, and notice
that Northstar's current process gives no clear answer for who is notified, how other drafts
built from the same source are identified, or how the source document itself gets corrected.
Event inject 3 (a model provider changes output behaviour) and event inject 8 (a vendor changes
regional availability for a service component) are both change-management problems arriving
from outside Northstar's control, which is exactly why change management needs to cover
vendor-initiated change, not only changes Northstar initiates itself - the case notes Northstar
prefers services hosted in approved regions, so inject 8 could force an unplanned migration
decision under time pressure. The IT team's limited capacity for custom code (see constraints)
is a production-readiness constraint that should shape monitoring design directly: whatever is
built needs to be operable by a small team without extensive bespoke tooling, which argues for
monitoring built on standard platform capabilities rather than a custom observability stack.

## Questions for reflection

- Working through event inject 7 as an incident: what evidence would Northstar need to have
  logged in advance to identify every other draft affected by the same root cause?
- How should Northstar's change management process treat a routine update to the proposal
  library or service catalogue - as a data change requiring review, or as routine content
  maintenance outside the process?
- If event inject 8 forces a regional migration, what would make that migration reversible
  versus a one-way commitment?
- Given the IT team's limited capacity for custom code, which monitoring capabilities should
  Northstar buy or use as standard platform features rather than build?
- What operational evidence would Northstar want on hand if a client or regulator later asked
  how a specific proposal claim was produced?

## Common misconceptions

- The application team owns every risk.
- Monitoring model latency is sufficient.
- A managed service transfers accountability.

## Summary

Production readiness is tested by whether someone outside the build team could operate the
system from its documentation alone, and monitoring is only useful if it covers evaluation and
control outcomes, not just cost and uptime. Northstar's incident and vendor-change scenarios
show that both incident management and change management need to work for events the
organisation does not initiate itself - a stale reference discovered by a client, or a
provider's own model or regional changes - and that the evidence needed to respond well has to
be designed in advance, not assembled after the fact.
