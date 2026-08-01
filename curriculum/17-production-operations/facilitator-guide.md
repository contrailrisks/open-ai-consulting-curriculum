# Facilitator Guide: Production Operations

## Session goal

Define how the system will be operated, monitored, changed and retired.

## Suggested agenda

| Segment | Time |
|---|---:|
| Opening scenario and objectives | 10 minutes |
| Core concepts | 35 minutes |
| Guided example | 20 minutes |
| Break | 10 minutes |
| Group exercise | 45 minutes |
| Peer challenge | 20 minutes |
| Debrief and next steps | 15 minutes |

## Opening prompt

Ask learners to describe a situation where a technology solution was proposed before the
business problem was understood.

## Facilitation guidance

- Run event inject 7 as a live incident walkthrough if a group has not already used it: ask
  who is notified, how other affected drafts are found, and how the source document gets fixed.
  Most groups will have a detection story but not a containment story.
- Ask whether a group's monitoring design covers evaluation and control outcomes, or only cost,
  latency and uptime. The latter looks complete and usually is not.
- When a group proposes custom tooling, ask how it would be operated by Northstar's small IT
  team without the people who built it. Push toward standard platform capabilities where possible.
- Ask whether change management in the group's design covers vendor-initiated change (event
  injects 3 and 8), not just changes Northstar makes on purpose.
- Make uncertainty explicit; do not let "we would monitor for issues" pass without a
  specification of what is monitored and what response it triggers.
- Avoid turning the session into a product demonstration.

## Common misconceptions to challenge

- The application team owns every risk.
- Monitoring model latency is sufficient.
- A managed service transfers accountability.

## Debrief questions

- Walking through event inject 7 as an incident: what logging would Northstar have needed in
  place beforehand to identify every other draft built from the same stale source?
- Did your group's change management process account for vendor-initiated changes like event
  injects 3 and 8, or only for changes Northstar makes deliberately?
- Could someone outside your group operate the system you designed using only your
  documentation? Where would they get stuck?
- What in your monitoring design would actually have caught a quality problem, as opposed to
  an availability or cost problem?
- If Northstar had to migrate away from a vendor unexpectedly (event inject 8), what would make
  that migration fast versus slow?

## Facilitator preparation

Before the session, work through event inject 7 as a full incident end to end - detection,
containment, communication, evidence, recovery - so you can push groups past "we would fix the
draft" toward the harder questions about finding other affected drafts and correcting the
source. A strong learner answer treats logging and change records as something designed in
advance for exactly this scenario; a weak answer treats incident response as an improvised
reaction with no evidentiary trail to draw on. A common trap is designing an elaborate
monitoring dashboard that tracks system health but not output quality or control triggers -
point this out if it appears. Facilitators should keep the EU AI Act reference brief and
practical (a driver for logging and human-oversight design) and should not attempt to give
authoritative compliance advice; disclose where your own production-operations experience with
AI systems specifically, as opposed to conventional software, is limited.
