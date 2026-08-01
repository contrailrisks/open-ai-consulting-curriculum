# Facilitator Guide: AI Evaluation

## Session goal

Define and test what working means for the selected use case.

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

- Push every group to state, in one sentence, what decision their evaluation result would
  inform and who is mandated to act on it. If they cannot, the evaluation design is not
  finished, however sophisticated the metrics look.
- When a group proposes reusing the proposal library as an evaluation dataset, ask directly
  how they would handle the 35 percent with unknown approval status. This is the single most
  useful trap in this module - most groups will not think of it unprompted.
- Distinguish, out loud, evaluation-once-at-launch from evaluation-as-ongoing-monitoring.
  Groups often design only the former and call it complete.
- Ask whether false positives and false negatives are treated the same way in their thresholds.
  A design that has not asked this question usually has a single blended pass rate that hides
  the risk that matters most.
- Make uncertainty explicit - do not let a rubric or score be presented as more precise than
  the underlying judgment actually is.
- Avoid turning the session into a product demonstration.

## Common misconceptions to challenge

- One score captures overall quality.
- Model-based evaluation is objective.
- A passed pilot test removes the need for monitoring.

## Debrief questions

- What did your group decide to do with the roughly one-third of the proposal library that has
  no approval status, and did that decision get written down as an assumption?
- Which part of your evaluation would catch a proposal that is factually accurate but wrong
  for the client it is being sent to?
- If the model provider changed behaviour tomorrow (event inject 3), how long would it take
  your group's design to detect a quality regression?
- Where did your group use a single aggregate score, and what did that score hide?
- Who, specifically, would be told to stop the pilot if your evaluation thresholds were breached?

## Facilitator preparation

Before the session, work through how you personally would build an evaluation dataset from
Northstar's messy proposal library - it is the fastest way to anticipate where groups will get
stuck. A strong learner answer names a specific decision the evaluation feeds and treats the
approval-status gap in the data as a design problem to solve, not a data-cleaning nuisance to
mention in passing. A weak answer produces a plausible-sounding rubric with no owner, no
re-run trigger, and no acknowledgment that its own training data is unreliable. The most common
trap is treating "we ran an evaluation" as equivalent to "we know the system works" - probe
whether the evaluation was ever repeated, and against what would trigger a repeat. Facilitators
should disclose where their own hands-on evaluation experience is limited rather than
improvising authority on methods they have not used.
