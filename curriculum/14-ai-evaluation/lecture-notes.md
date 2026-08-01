# Lecture Notes: AI Evaluation

## Introduction

Define and test what working means for the selected use case.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Evaluation questions

Evaluation begins with the decisions the organisation needs to make, not with a generic
benchmark. Before choosing metrics, force a specific answer to: what decision does this
evaluation result feed - ship, hold, roll back, escalate - and who makes that decision. An
evaluation that produces a number nobody is mandated to act on is theatre. It is also worth
separating two questions that get conflated: "does the system work" (a capability question,
answered once per version) and "is the system still working" (a monitoring question, answered
continuously). The first justifies a launch; only the second justifies keeping it running.

## Test dataset

The dataset should include normal, difficult, edge, failure and adversarial cases. In practice,
most organisations under-invest in the last two categories because they are less visible and
less satisfying to build than a set of typical examples. A useful check: if every case in your
dataset would score well from a system that copies its single most common past output, the
dataset is not testing anything. Difficult and adversarial cases should specifically probe the
failure modes identified during reliability design (module 13) - the two activities should
share a failure-mode list, not be developed independently by different people.

Where does the dataset come from? Pulling historical outputs is tempting because it is cheap,
but historical outputs reflect whatever quality bar was already in place - if that bar was
inconsistent, the dataset inherits the inconsistency, and the evaluation quietly validates
against a moving target rather than a defined standard.

## Evaluation methods

Deterministic checks are suitable for exact requirements - does a required clause appear, does
a claim cite a source, does the output stay within a length limit. Human and model-based
reviews can assess qualities such as relevance or completeness, with known limitations: human
review is slow, expensive and inconsistent between reviewers unless a rubric is used and
calibrated; model-based review is fast and consistent but can share the same blind spots as
the system being evaluated, and tends to reward fluency over correctness. A defensible
evaluation design usually blends the three, using deterministic checks for anything that can be
checked deterministically and reserving the more expensive methods for what genuinely requires
judgment.

## Thresholds

Thresholds should reflect business impact, review capacity and error asymmetry - a 90 percent
pass rate is not inherently good or bad; it depends on what the other 10 percent costs and who
absorbs that cost. Error asymmetry matters particularly where false positives and false
negatives have different consequences: a system that occasionally omits a useful past example
is a productivity loss, while a system that occasionally invents one is a credibility and
possibly a legal risk. These should not share a threshold.

## Regression and drift

Evaluation should continue after changes to models, prompts, data or workflows. A model update
from a provider, a small prompt edit made to fix one complaint, or a change in the underlying
document set can all silently shift behaviour outside the cases anyone thought to retest. The
practical discipline is to keep the evaluation dataset and thresholds as an artefact separate
from the system itself, so re-running it after any change is cheap rather than requiring a new
project.

## Applying the ideas to Northstar

Northstar's proposal library is the obvious source for an evaluation dataset, but event inject
1 - 35 percent of proposals carry no approval status - means a naive sample will silently mix
approved, superseded and possibly incorrect examples into what the team treats as ground truth.
Before any evaluation work starts, someone needs to decide how to label or exclude that portion,
and record that decision as an assumption, not skip it. The Head of Delivery's concern that
reused content can be accurate but wrong for a new client points to a specific evaluation
dimension that a generic relevance score will not capture: client and engagement fit, which
probably needs a rubric-based human check rather than a deterministic one. Event inject 3 -
the provider announces a model update with different output behaviour - is a direct prompt to
apply the regression discipline: if Northstar's evaluation dataset lives only as a one-off pilot
artefact, re-running it after the vendor's change becomes a new project rather than a routine
task, and the gap is exactly where quality drift would go unnoticed. Finally, since the Finance
Director wants a conservative business case and no business unit has agreed to own evaluation
after the pilot, an evaluation plan for Northstar has to answer "who re-runs this and against
what budget" as concretely as it answers "what does this test."

## Questions for reflection

- How would you construct a defensible evaluation dataset from the Northstar proposal library
  given that a third of it has no known approval status?
- What decision is Northstar's evaluation actually meant to inform, and who is mandated to act
  on the result?
- Which quality dimension for Northstar proposals needs human or model-based judgment, and
  which can be checked deterministically?
- If the model provider changes behaviour as in event inject 3, what would trigger Northstar to
  re-run evaluation, and does that trigger exist today?
- Are the costs of a false positive (an invented claim reaching a client) and a false negative
  (a useful precedent missed) treated with the same threshold in your design, and should they be?

## Common misconceptions

- One score captures overall quality.
- Model-based evaluation is objective.
- A passed pilot test removes the need for monitoring.

## Summary

Evaluation is only useful when it is tied to a decision someone is mandated to act on, built
from a dataset that deliberately includes hard and adversarial cases rather than only typical
ones, and repeated after any change to the model, prompt, data or workflow. A single aggregate
score obscures more than it reveals; the quality of an evaluation design shows up in whether
its thresholds match the actual asymmetry of the errors it is meant to catch.
