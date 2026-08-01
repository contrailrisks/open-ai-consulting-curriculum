# Lecture Notes: AI Economics and Business Impact

## Introduction

Build a credible economic model and distinguish forecast benefit from realised value.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Baseline economics

Estimate volume, labour, delay, rework, error and opportunity costs using transparent
assumptions. The discipline that separates a credible baseline from a hopeful one is showing
the arithmetic, not just the conclusion: state the number of proposals per month, the average
hours per proposal by role, and the loaded cost per hour, so a sceptical Finance Director can
challenge any single input without rejecting the whole model. A baseline built this way survives
contact with someone who disagrees with one assumption; a baseline presented as a single final
number does not.

## Operating cost

Include model usage, infrastructure, integration, review, monitoring, support and failure
costs. Model usage is usually the smallest and most visible line item, which makes it a poor
proxy for total cost - it is easy to quote and easy to underestimate everything else against.
Review cost deserves particular attention: if a human must check every output before it is
used, that review time is a real, recurring operating cost, not a one-off transition cost, and
it can grow rather than shrink over time if reviewers become more cautious rather than less
(see the Northstar example below).

## Benefit categories

Benefits may include capacity release, faster cycle time, quality improvement, revenue support
and risk reduction. These are not equally easy to monetise. Cycle-time reduction is directly
observable; capacity release only becomes a cash benefit if the freed time is actually
redeployed to something valuable, which requires a management decision, not just a stopwatch.
Quality improvement and risk reduction are the hardest to quantify credibly and are often the
ones most tempting to inflate - a rigorous business case treats them as narrative evidence
supporting the decision rather than as line items with invented dollar values.

## Sensitivity

Use conservative, expected and optimistic cases to show uncertainty. The conservative case
should be genuinely conservative - built from the least favourable defensible assumption on
each input, not merely the expected case shaded down by a fixed percentage. A business case
that only survives in the optimistic scenario is not ready for a funding decision.

## Realised value

Post-deployment measurement should compare actual outcomes with the baseline and forecast, on
a fixed cadence, using the same definitions used in the forecast. This is where most economic
cases actually fail: not at the forecasting stage, but because nobody re-measures after go-live,
so the forecast is never checked against what happened and stands uncorrected in every future
business case.

## Applying the ideas to Northstar

Event inject 5 is the central worked example for this module: human review time increases
during the pilot because reviewers check AI-generated content more carefully than they checked
manually drafted content. This directly attacks the most common assumption in AI business
cases - that drafting time saved converts cleanly into net time saved - and shows why operating
cost (review) and benefit (capacity release) cannot be estimated independently of each other.
A credible Northstar business case would model review time as a variable that could move in
either direction post-deployment, not a fixed reduction. The Finance Director's explicit
refusal to accept assumed time savings as cash savings maps onto the capacity-release problem
directly: senior consultants spending less time searching for documents is only a cash benefit
if Northstar redeploys that time to billable work or headcount reduction, and the case notes no
such management decision has been made. The twelve-week pilot window (see constraints) is also
a measurement design constraint: it is long enough to observe cycle time and review-time shifts,
but probably too short to observe a stable adoption pattern or true quality trend, so any
realised-value comparison at week twelve should be presented as early evidence, not a final verdict.

## Questions for reflection

- If review time increases as in event inject 5, what happens to the net benefit claimed for
  faster proposal drafting?
- What would the Finance Director need to see before accepting a capacity-release benefit as a
  cash saving at Northstar?
- Which Northstar benefit category (capacity, cycle time, quality, revenue, risk) is most at
  risk of being estimated using invented numbers, and how would you defend against that?
- Given the twelve-week pilot constraint, what can realistically be measured by the end of the
  pilot, and what can only be claimed as a forecast?
- What is the conservative case for Northstar's business case, and is it built from
  defensible worst-plausible inputs or just a discount on the expected case?

## Common misconceptions

- Time saved always becomes cash saved.
- Model cost is the main operating cost.
- ROI can be proven before deployment.

## Summary

A credible AI business case shows its arithmetic and treats operating cost - especially human
review - as seriously as it treats benefits. Northstar's own pilot data, in the form of
increasing review time, is a direct illustration of why time saved on drafting does not
automatically become cash saved: the benefit only materialises if freed capacity is
deliberately redeployed, and the twelve-week pilot window is enough to surface early signals
but not to prove realised value.
