# Facilitator Guide: Building a Useful Prototype

## Session goal

Build a narrow prototype that tests the most important assumptions.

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

Require every group to write their prototype's core assumption as a falsifiable sentence before
they design anything, and reject "show that AI can help with proposals" as not specific enough —
ask what a failed result would look like. Groups that cannot answer this quickly have written a
mission statement, not a testable assumption, and need to go back before moving on.

Watch closely for groups that treat "minimal" as license to skip permission-aware access on the
delivery repository. This is the single most likely corner to be cut under exercise time
pressure, and it is exactly the wrong one to cut given the CISO's documented concern and the
case's security event inject. If a group's prototype design has no access control on delivery
content, stop and ask what happens if a user asks for a restricted client's material — don't wait
for the debrief to raise it.

Push groups to describe their production gap honestly rather than as a formality tacked on at the
end. A group whose production gap section is one vague sentence ("needs more testing") has not
done the analysis; a strong group can name specific missing pieces — who owns model evaluation
after the pilot, what happens if reviewer time increases rather than decreases, what security
control exists only informally right now.

If you introduce the incident event inject (an old client name nearly sent externally), use it to
test whether groups' validation approach would actually have caught it — a generic "human review
will catch this" answer is weaker than a specific deterministic check.

## Common misconceptions to challenge

- A polished interface proves business value.
- Prototype shortcuts can remain undocumented.
- Using a large model compensates for weak workflow design.

## Debrief questions

- State your group's core assumption as a single falsifiable sentence. Would a neutral observer
  agree on whether the pilot proved or disproved it?
- Where did your prototype design deliberately cut a corner, and where did you refuse to, given
  the twelve-week constraint? A strong answer distinguishes the two explicitly; a weak answer
  treats every simplification as equally acceptable.
- Does your design include a specific, checkable safeguard against sending a draft with a
  superseded client reference, given the incident event in the case? What would that check
  actually look like?
- What does your production gap say about post-pilot ownership, and is that gap something the
  client would find acceptable to read?
- If reviewer time increased during your pilot instead of decreasing, would your design have
  surfaced that as a measured result, or only as an impression someone mentioned afterward?

## Facilitator preparation

Before the session, prepare one short example — real or realistic — of a prototype that looked
impressive in a demo but had never been tested against messy real data, so you can use it to
illustrate the gap between polish and evidence quickly rather than only asserting the point.
Reread the constraints and event-injects files immediately beforehand, since this module draws
directly on the twelve-week window, the CRM-replacement restriction, the security probe, and the
incident event, and the debrief is much stronger when you can tie a group's design choice back to
a specific case detail rather than a generic prototyping principle.
