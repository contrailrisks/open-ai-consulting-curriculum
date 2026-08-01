# Facilitator Guide: How Language Models Work

## Session goal

Explain the main components and failure modes of language-model applications without requiring advanced mathematics.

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

Show learners a fluent, well-formatted paragraph of "output" (write one on the spot, or use
a proposal excerpt) and ask them to identify what, if anything, in its wording tells them
whether it is grounded in a real source. Most will find nothing — that is the point of the
session.

## Facilitation guidance

- When a group says "we'll use retrieval to fix hallucination," push them to explain what
  happens when the retrieved document is itself wrong, outdated or unapproved — retrieval
  changes the failure mode, it does not remove it.
- If a group treats a tool call as safe because "the model decided to make it," stop and
  ask what validates the call before it executes.
- Watch for learners equating a longer prompt or bigger context window with a better
  answer; ask them what evidence supports that for their specific design.
- Ask groups to point to the exact place in their architecture where conflicting source
  documents would be resolved, and by what rule.
- Keep the discussion anchored to Northstar's actual data sources (proposal library,
  delivery repository, service catalogue, policy repository) rather than abstract examples.

## Common misconceptions to challenge

- A longer prompt is always better.
- Retrieval eliminates hallucinations.
- Tool use makes a model autonomous and trustworthy.

## Debrief questions

- A weak answer says retrieval will "solve" accuracy; a strong answer names which specific
  Northstar source is unreliable (the mixed-quality proposal library, the outdated service
  catalogue entries, the multi-version policy repository) and how the design accounts for
  that unreliability rather than assuming it away.
- Ask each group to walk through event inject 2 (a test user requesting a restricted
  client folder's content) against their own retrieval design. The common trap is a design
  where retrieval has broader reach than the underlying document permissions — surface
  this explicitly if no group catches it themselves.
- Ask what their design does when two retrieved documents disagree. Groups that have not
  thought about conflict handling usually have not thought about retrieval quality at all.
- Ask where in the design a tool call is validated independently of the model's own
  justification for making it.
- Ask which failure mode (fabrication, missing context, injection, stale knowledge,
  inconsistent formatting) their design is currently least protected against, and why.

## Facilitator preparation

Re-read the data-inventory.md sensitivity and known-issue columns closely before the
session — the debrief depends on learners connecting retrieval-quality concepts to those
specific rows rather than discussing retrieval in the abstract. Have a concrete example
ready of a plausible-looking fabricated answer (write one from a made-up but realistic
Northstar detail) to use if a group struggles to see how fluency can mask invention.
Facilitators should disclose where their own experience with retrieval or tool-use
architectures is limited.
