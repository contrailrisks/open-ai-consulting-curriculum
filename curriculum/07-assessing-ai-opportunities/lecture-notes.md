# Lecture Notes: Assessing AI Opportunities

## Introduction

Prioritise opportunities using value, feasibility, risk and readiness.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## The four-move opportunity read

This module teaches one repeatable sequence for turning a vague request into a defensible
recommendation. Run it in order; skipping a move is the most common cause of a weak
recommendation.

1. **Reframe** — restate the client's request as a named business problem, with no mention of
   AI, and generate at least three candidate interventions before favouring any of them.
2. **Test fit** — check suitability (could a model plausibly do this well?) and readiness (can
   the organisation deliver it safely right now?) separately. They pull apart more often than
   they align.
3. **Weigh** — score value against feasibility, delivery risk and regulatory burden, and make
   the weighting itself visible so disagreement can be discussed rather than hidden in a single
   number.
4. **Recommend** — sort every candidate into one of five categories: act now, investigate,
   improve the process first, use conventional automation, or do not pursue.

The sections below walk through each move in order.

## Move 1: Reframe (opportunity generation)

Begin with process problems and desired outcomes, then consider multiple interventions.
A common mistake is to start from a technology ("we should use an AI assistant") rather
than from a business problem ("proposal turnaround is too slow and inconsistent"). Working
backwards from a named technology tends to produce a solution looking for a use case, and it
biases the team toward one intervention before alternatives have been considered.

A useful discipline is to generate at least three candidate interventions per problem before
narrowing. For a search-and-reuse problem, candidates might include: better metadata and
tagging on existing repositories, a conventional search index with filters, a retrieval-based
assistant, or simply retiring duplicate templates. Only some of these involve a model at all.
Naming the non-AI alternatives is what makes the eventual AI recommendation credible rather
than assumed.

## Move 2: Test fit (suitability and readiness)

### Suitability

AI is more suitable where useful patterns exist, inputs can be represented, uncertainty is
manageable and human review is possible where needed. Suitability is a spectrum, not a gate.
A task can be suitable for AI assistance (drafting a first pass) while being unsuitable for AI
autonomy (sending the result to a client without review). Keeping these two questions separate
— "can a model do part of this well?" and "can it be trusted to do all of it unsupervised?" —
avoids collapsing feasibility and governance into a single yes/no judgement.

### Readiness

Data, ownership, process stability, integration and adoption readiness influence delivery
risk, independently of whether the underlying task is technically suitable for AI. A highly
suitable use case with no data owner, an unstable process, or a workforce that will actively
resist the tool is a high-risk engagement even though the model would technically work. Low
readiness does not necessarily mean "do not pursue" — it often means "the first phase of work
is readiness, not the AI system itself."

## Move 3: Weigh (value, risk and regulatory burden)

### Regulatory risk as a factor in the assessment

Feasibility and value are not the only variables. The regulatory classification of a use case
affects its commercial attractiveness independently of how well it would work technically. A
use case that would be classified as high-risk under a framework such as the EU AI Act carries
obligations — risk management, data governance, technical documentation, human oversight,
logging — that add cost and time even to a small pilot. Two use cases with identical technical
feasibility can have very different commercial profiles once one of them sits inside a
regulated category and the other does not. This does not disqualify high-risk use cases; it
means the compliance burden belongs in the same prioritisation conversation as value and
readiness, not treated as a separate legal problem to solve after the business case is agreed.

### Prioritisation

A score supports discussion but does not replace judgement. Weighting should reflect the
organisation's context: a company chasing visible short-term progress will weight time-to-value
differently from one absorbing a compliance finding. Scoring frameworks are useful for
structuring disagreement — making explicit that two people rank an opportunity differently
because they weight risk differently, not because one of them is wrong.

## Move 4: Recommend

Useful categories include act now, investigate, improve the process first, use conventional
automation and do not pursue. "Improve the process first" and "use conventional automation" are
frequently skipped in practice because they are less exciting to propose, but a consultant who
never recommends them is not doing opportunity assessment — they are doing solution selling.

## Applying the ideas to Northstar

Northstar's transformation team has been asked to "introduce AI" and defaulted to "an internal
chatbot" before any opportunity assessment took place. Applying this module means reopening
that decision rather than accepting the brief as given.

Start from the current process and its documented pain points, not from the chatbot idea:
search across shared drives and document platforms takes 30 minutes to several hours; teams
often use the most recent document they can find rather than the approved one; different
business units maintain separate templates; senior reviewers repeatedly correct the same
wording; some proposals still reference previous clients that should have been removed. These
are at least three distinct problems (findability, template fragmentation, review load), and
they do not all point to the same intervention. Findability might be solved largely by fixing
metadata and access control in the proposal library and delivery repository. Repeated reviewer
corrections point toward a different intervention — drafting assistance with mandatory human
sign-off, which is closer to what the Head of Sales actually wants.

Suitability and readiness diverge sharply across candidate interventions. Drafting from
retrieved content is a plausible fit for a language model (pattern-rich, human review already
exists as step 8 of the proposal process). But readiness is weak: the CRM has incomplete
fields, the proposal library has "mixed status and quality," and the DPO has not yet clarified
data sources or retention. A learner who recommends "act now" on a drafting assistant without
naming these readiness gaps has skipped the module's core discipline.

The regulatory dimension is present but secondary here: proposal drafting with mandatory human
approval is unlikely to land in a high-risk category, but if a later phase adds automated
pricing recommendations that influence commercial terms without review (see the scope-creep
event where the sponsor requests exactly this), the risk classification of the system could
change. Flagging that shift early is part of the assessment, not an afterthought once it
happens.

## Questions for reflection

- Northstar's brief names a solution ("a chatbot") before naming a problem. What in the case
  evidence would you use to argue for a different intervention, and what would you still need
  to ask the Head of Sales or COO to confirm it?
- The proposal library and delivery repository are described as having "mixed status and
  quality" and "access varies by project." Which of these is a suitability problem and which is
  a readiness problem, and does that distinction change what you would recommend first?
- If two interventions score similarly on value and feasibility, what would make you prefer
  "improve the process first" over "act now" for one of them?
- Which stakeholder's priorities would most change your recommendation if you weighted them
  more heavily — the CEO's timeline pressure, the Finance Director's conservatism, or the
  CISO's security concerns?
- If a later phase of the Northstar engagement added automated pricing recommendations, how
  would that change the regulatory risk profile of the system, and would it change your
  recommendation about pursuing it?

## Common misconceptions

- The highest theoretical value should always win.
- A numeric score is objective truth.
- Low-risk pilots do not need strategic relevance.

## Summary

The four-move opportunity read — reframe, test fit, weigh, recommend — separates three
questions that are often collapsed into one: is this task a good technical fit for AI, is the
organisation ready to deliver it safely, and is it commercially and strategically worth doing
given its risk profile. A scoring framework helps structure the comparison between candidate
interventions, but it does not replace the judgement of naming assumptions, flagging what is
unknown and being willing to recommend against AI when a simpler intervention would meet the
same outcome.
