# Lecture Notes: Commercial and Delivery Models

## Introduction

Design a commercially clear engagement without hiding uncertainty.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Commercial models

Common approaches include fixed price, time and materials, milestones, retainers and managed
services. Each shifts risk between consultant and client differently. Fixed price puts
estimation risk on the consultant — if data quality turns out worse than expected, the
consultant absorbs the extra effort or renegotiates. Time and materials puts that risk on the
client — the client pays for however long discovery of the problem actually takes, which is
uncomfortable for a finance function that wants a predictable number up front. Milestone
structures split the difference by tying payment to demonstrated progress, but only work if the
milestones are genuinely verifiable and not just calendar dates.

No commercial model removes uncertainty; each one only decides who carries it. A consultant who
proposes fixed price for a project with substantial unknowns about data quality has not made the
project less risky — they have made themselves the insurer of a risk they cannot yet size.

## Paid discovery

Discovery has independent value and reduces uncertainty for later phases, and it should be
sold and delivered as a distinct engagement with its own deliverable, not folded silently into
the first phase of build work. A paid discovery phase produces something the client keeps even
if they choose not to proceed: a data quality assessment, a scoped recommendation, a clearer
opportunity ranking. Treating discovery as free pre-sales work is a common way that consultancies
absorb the client's uncertainty for nothing, and it also removes the client's incentive to
provide access and attention during discovery, since nothing is being purchased.

## Pricing uncertainty

Unknown data quality, integrations and stakeholder availability should be reflected in
assumptions and contingencies, stated explicitly in the proposal rather than absorbed silently
into a margin buffer. A proposal that says "we assume the proposal library's approval-status
metadata is at least 80 percent complete; if it is materially worse, scope and price will be
revisited" is more honest and more defensible than a single number with an invisible buffer
built in. Stating assumptions this way also gives the client a lever: they can choose to invest
in cleaning the data before the engagement starts, rather than only discovering the cost of
dirty data after the fact.

## Commercial boundaries

Terms should address payment, change control, third-party costs, intellectual property,
warranties and responsibilities. Change control deserves particular attention in AI engagements
specifically, because two categories of change are common and easy to miss in a standard
contract template: a change in scope requested by the client (the usual case) and a change in
the underlying model or vendor service that the consultant does not control. A contract that
only has a change-control clause for the former will not have language for the latter, and
model or vendor changes happen on a timeline the consultant does not set.

## Exit and handover

A client should understand how the solution can be operated, transferred or discontinued. For
an engagement with a small internal IT team, this is not a formality — it determines whether the
delivered system is something the client can actually run once the consultant leaves, or a
system that quietly becomes unsupported the day the engagement ends. Handover terms should name
who owns model evaluation and prompt or configuration changes after the pilot, not leave that
as an unstated assumption.

## Applying the ideas to Northstar

Northstar's case pack states directly that "no business unit has agreed to own model evaluation
after the pilot" and that "the finance team requires a conservative business case." These two
constraints should shape the commercial model chosen, not just the scope. A pure fixed-price
build-and-leave engagement would hand Northstar a system nobody is committed to operating —
exactly the ownership gap the case flags. A retainer or a defined post-pilot support phase, with
an explicit named owner, closes that gap; proposing fixed-price delivery without addressing it
is answering the wrong question.

Pricing uncertainty is concrete and specific in this case, not hypothetical: the proposal
library and delivery repository are described as having "mixed status and quality," and one of
the facilitator event injects reveals that 35 percent of proposals have no approval status at
all. A consultant who prices the Northstar pilot as a fixed sum without a stated assumption
about data quality — and a stated response if that assumption turns out to be wrong — is
carrying an unpriced risk. Paid discovery is a strong fit here: a short, separately scoped phase
to assess the real state of the proposal library and delivery repository would materially change
the confidence of any later price.

Commercial boundaries should account for the IT team's limited capacity to support custom code,
which pushes toward managed or vendor-hosted components over bespoke integration, and toward
change-control language that covers vendor-side changes, not just client-requested scope
changes — the case's vendor-change event inject (a provider altering regional availability for
one service component) is exactly the kind of change a standard client-change-request clause
does not cover. Exit and handover terms should name a specific owner for post-pilot model
evaluation, since the case explicitly states none currently exists — leaving it unnamed in the
commercial terms simply reproduces the gap the case already describes.

## Questions for reflection

- Given that Northstar's data quality is genuinely uncertain (the proposal library has "mixed
  status and quality"), which commercial model would you propose, and what specific assumption
  would you state to protect against that uncertainty?
- Would you recommend a separately priced discovery phase before committing to a fixed price for
  build? What would discovery need to produce to justify being sold on its own?
- The case states no business unit currently owns model evaluation after the pilot. How would
  you write that into the commercial terms so it is not left as an assumption?
- How would you draft a change-control clause that covers a vendor-side change (like the
  regional-availability event in the case) as well as a client-requested scope change?
- If the Finance Director rejected your business case as too optimistic, what number in your
  proposal would you expect them to challenge first?

## Common misconceptions

- Value pricing means charging the highest amount possible.
- Fixed price removes uncertainty.
- Support is automatically included after delivery.

## Summary

Commercial models do not eliminate uncertainty in an AI engagement; they decide who bears it,
and that allocation should be a deliberate choice rather than a default. Pricing uncertainty
honestly — stating the assumptions a price depends on, and treating discovery as a distinct
paid deliverable — is more defensible than absorbing risk silently into a single number.
Commercial terms should also close the ownership and change-control gaps that are specific to
AI delivery: who operates the system after the pilot, and what happens when the vendor, not the
client, changes something the engagement depends on.
