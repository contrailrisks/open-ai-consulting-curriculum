# Facilitator Guide: The AI Application Stack

## Session goal

Move from model-centric thinking to complete application architecture.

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

Ask learners to draw, in two minutes and without help, every layer data would pass through
between a sales manager typing a request and a finished proposal draft appearing on screen.
Most first attempts will show only "user, model, answer" — use the gap to introduce the
full stack.

## Facilitation guidance

- When a group's architecture diagram has a box labelled "AI" with no internal detail,
  make them decompose it into interface, identity, orchestration, data, integration,
  controls and monitoring before moving on.
- Ask explicitly, for each data source a group proposes connecting, who can access it today
  and whether the design preserves or flattens that access boundary.
- Treat "a human reviews it" as an unfinished answer until the group states the reviewer's
  authority, the time available, and what evidence they see.
- Introduce an event inject (model change or regional availability) partway through the
  exercise and watch whether groups have any operational fallback, or whether the
  architecture silently assumed the vendor would always behave the same way.
- Redirect groups that spend disproportionate time debating which model to use — for this
  module, that choice matters far less than the surrounding architecture.

## Common misconceptions to challenge

- The model is the whole application.
- A prototype diagram is sufficient for production.
- Cloud services remove the need for ownership.

## Debrief questions

- A weak answer names the model provider as the main design decision; a strong answer can
  point to specific layers (identity and access control connecting the delivery
  repository's project-varying permissions to the retrieval layer, for instance) as the
  layers doing the actual risk-bearing work.
- Ask groups to trace one document from Northstar's delivery repository through their
  design end to end. The common trap is a design that never states where that document is
  logged, cached or sent to a third party — surface this gap if the group does not.
  Ask whether their "human must approve" control would survive event inject 4 (senior
  consultants refusing to review because they believe the system owns accuracy) — does
  their design give the reviewer real authority and time, or just a sign-off button?
- Ask what happens to the business process in their design if the model provider changes
  output behaviour overnight (event inject 3) or regional availability changes for one
  component (event inject 8).
- Ask which layers of their design Northstar's small IT team could realistically operate
  and maintain, given the constraint on custom code capacity.

## Facilitator preparation

Sketch your own reference architecture for the Northstar proposal-drafting case before the
session — interface, identity, orchestration, model, data, integrations, controls,
monitoring, operations — so you can supply missing layers by name if a group's diagram
stays shallow. Re-read constraints.md and event-injects.md so you can introduce a relevant
inject at the right moment rather than generically. Facilitators should disclose where
their own production-architecture experience is limited.
