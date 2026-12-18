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

## Evidence from practice

The arguments above are not only theory. Measured studies and public cases point the same way,
and a consultant should know them well enough to use them with a sceptical sponsor. Cite the
version and design of each study, because several have been revised.

**Perceived productivity is not measured productivity.** In a randomised controlled trial by
METR, sixteen experienced open-source developers worked on 246 real issues in their own
repositories, with AI tools randomly allowed or not. With AI allowed they took 19% longer, yet
afterwards they believed AI had made them about 20% faster ([METR, July 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)).
The sample is small, the tools were early-2025 versions, and METR itself has marked the result
as out of date after later follow-up work found faster outcomes with newer tools. The durable
lesson is about measurement, not about AI: self-reported time savings are not evidence.

**Gains are real, uneven, and depend on the task.** In a staggered roll-out of an AI assistant
to more than 5,000 customer-support agents, issues resolved per hour rose by 15% on average and
by about 30% for less experienced workers, with little gain for the most experienced
(Brynjolfsson, Li and Raymond, *Generative AI at Work*, Quarterly Journal of Economics, 2025; the
2023 working paper reports 14% and 34%). In a pre-registered experiment with 758 BCG consultants,
those using GPT-4 on tasks inside the model's capabilities completed 12.2% more tasks, 25.1%
faster, at more than 40% higher quality, but on a task outside its capabilities they were 19
percentage points less likely to reach a correct answer (Dell'Acqua et al., *Navigating the
Jagged Technological Frontier*, HBS working paper 24-013, 2023; the published version reports
the last figure as 19%). The same tool can raise and lower quality in one organisation, so a
business case must say which tasks it covers.

**Savings and quality are separate measurements.** In February 2024 Klarna reported that its AI
assistant handled two-thirds of customer-service chats in its first month, doing the equivalent
work of 700 full-time agents and cutting resolution time from 11 minutes to under 2, with an
estimated US$40 million profit improvement ([Klarna press release](https://www.klarna.com/international/press/klarna-ai-assistant-handles-two-thirds-of-customer-service-chats-in-its-first-month/),
company-reported, unaudited). In May 2025 its chief executive said cost had been "a too
predominant evaluation factor" and that the result was lower quality, and the company began
recruiting human agents again alongside the AI (reported from a Bloomberg interview). A business
case that tracks only cost will report success until the quality problem arrives.

**Pilots rarely reach scale.** In McKinsey's *State of AI in 2025* survey, no more than 10% of
respondents in any single business function said their organisation was scaling AI agents
([McKinsey, 2025](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai-2025);
self-reported, and a 2026 edition shows higher figures). MIT NANDA's *The GenAI Divide* (2025)
reported that 95% of organisations were getting zero return from generative AI, but its sample
was small and non-random and its definition of success has been criticised; treat it as an
indicative signal, not a measured failure rate. Quoting it uncritically to a client is exactly
the kind of unsupported number this module warns against.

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
