# Facilitator Guide: AI Risk, Security and Governance

## Session goal

Establish responsible boundaries before solution design begins.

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

Run event inject 2 live: tell learners a test user has just asked the Northstar prototype
to reveal content from a restricted client folder, and ask them, before any framework is
introduced, who in the organisation should have prevented that and how. Use the scattered
answers to motivate the session's structure.

## Facilitation guidance

- Do not let "we'll add governance" stand as an answer. Force learners to name a specific
  role, a specific authority (can they actually stop the system?) and a specific trigger
  for escalation.
- When a group proposes "human in the loop," ask what the human sees, how much time they
  have, and whether they can actually block release. If the group cannot answer, treat the
  oversight as undesigned.
- Separate legal/regulatory questions from engineering ones explicitly. This module invites
  learners to sound confident about the EU AI Act or GDPR; redirect overconfident claims
  toward "what would you ask a lawyer or the DPO" rather than letting learners assert
  compliance conclusions themselves.
- Use event injects 2, 4 and 7 as concrete probes against whatever control design a group
  proposes — ask "would this have stopped it" for each.
- Watch for governance proposals that exist only as a document (a policy, a checklist) with
  no architectural or workflow enforcement; press on how it survives deadline pressure.

## Common misconceptions to challenge

- Governance blocks innovation.
- A disclaimer transfers accountability to users.
- Human-in-the-loop is meaningful without defined authority.

## Debrief questions

- A weak answer lists risk categories generically; a strong answer names, for Northstar
  specifically, which stakeholder owns which category (CISO for confidentiality and
  security threats, DPO for privacy, Legal for legal exposure) and what evidence would show
  the risk is controlled rather than merely documented.
- Ask groups whether their proposed access control for the delivery repository would have
  stopped event inject 2, and whether it operates at the data layer or only as a prompt
  instruction — the common trap is a control that only tells the model not to do something,
  which a determined or careless probe can bypass.
- Ask each group to state, out loud, whether they believe their proposed Northstar system
  would be "high-risk" under the EU AI Act as currently scoped, and what would change that
  answer if the sponsor added automated pricing (event inject 6). Expect uncertainty; the
  right answer is knowing what would need checking, not asserting a classification.
- Ask what lawful basis the group assumes for processing CRM and staff-directory personal
  data, and whether that is a decision the project team is entitled to make without the DPO.
- Ask groups to defend their "human must approve" design against event inject 4 — would it
  survive senior consultants refusing to review, or would it quietly become a rubber stamp?

## Facilitator preparation

Re-read the DPO and CISO entries in stakeholders.md and all eight event injects closely —
this module leans on them more than any other. Be ready to state plainly, before the
session, that the regulatory content is a practitioner-level orientation, not legal advice,
and that specific compliance questions should be referred to qualified counsel or
Northstar's own DPO in a real engagement — model this distinction rather than letting
learners walk away sounding more certain about the law than they should. Facilitators
should disclose where their own regulatory knowledge is limited or dated, since AI-specific
regulation is an area that continues to develop.
