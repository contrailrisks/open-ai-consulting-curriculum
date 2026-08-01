# Lecture Notes: Outcomes, Scope and Success

## Introduction

Turn a selected opportunity into a bounded and testable engagement.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Outcome statements

An outcome describes the change the client expects, not the activities the consultant
performs. "Build a retrieval-based drafting assistant" is an activity. "Reduce the time a
proposal lead spends locating and validating reusable content" is an outcome. The distinction
matters because activities can be completed while outcomes are missed — a team can ship a
working assistant that nobody trusts, is used inconsistently, or does not measurably change
proposal turnaround. Writing the outcome first, before any solution is named, is what keeps
the later solution accountable to something.

A well-formed outcome statement names who experiences the change, what the change is, and how
it would be noticed. A weak one is vague enough that almost any delivered system could claim to
satisfy it — "improve proposal quality" is close to unfalsifiable; "reduce the proportion of
proposals returned by senior review for factual correction" is not.

## Success criteria

Success criteria should be measurable, attributable where possible and connected to a
baseline. Attribution is the criterion teams most often skip: if proposal turnaround improves
during a pilot, was that caused by the new tool, by a seasonal dip in request volume, or by the
extra attention a pilot naturally gets from senior staff? Without a baseline captured before the
intervention, and without at least a rough plan for isolating cause, an improvement number is
a claim, not evidence.

A useful test for a success criterion: could two reasonable people, looking at the same data at
the end of the pilot, disagree about whether it was met? If yes, the criterion is not precise
enough yet.

## Scope boundaries

Scope states what is included, excluded and deferred. It should also identify client
responsibilities — data access, subject-matter expert time, sign-off authority — because
engagements fail as often from unclear client obligations as from unclear consultant
obligations. A scope document that only lists what the consultant will deliver, with nothing
about what the client must provide and by when, is incomplete.

Deferred items deserve explicit treatment, distinct from excluded ones. "Excluded" means not
part of this engagement at all. "Deferred" means acknowledged as valuable but intentionally
pushed to a later phase — and deferred items are exactly where scope creep tends to re-enter,
because they were never fully closed off.

## Pilot versus production

A pilot tests specific assumptions. Production requires reliability, security, operations and
ownership. Conflating the two is a common and costly error: a pilot that "worked" in a
controlled four-week window with an engaged sponsor and a small user group has not demonstrated
that the same system will hold up with untrained users, adversarial inputs, or six months of
content drift. The pilot's job is to produce evidence about a small number of named
assumptions, not to serve as a discount version of the final system.

## Definition of done

Done should include functional, quality, control and documentation conditions, and — for a
pilot specifically — a clear statement of what "done" does *not* mean, so that a successful
pilot is not silently reinterpreted as approval to go to production.

## Applying the ideas to Northstar

The gap between activity and outcome is visible immediately in Northstar's brief: the request
is "an AI assistant," which is an activity, not an outcome. The COO's actual interest —
shorter proposal turnaround and better reuse of previous work — is closer to a real outcome
statement, but it is still not measurable as written. A learner applying this module should
turn it into something like: "reduce the median time between opportunity assignment and a
senior-review-ready draft, without increasing the rate at which senior review sends drafts back
for factual correction." That single sentence already surfaces a tension the case does not
resolve on its own — faster drafting and lower correction rates could trade off against each
other, and the outcome statement should say which one wins if they conflict.

Baselines are a specific weak point in this case: the current process description gives a
range (search takes 30 minutes to several hours) but no rate for how often reused content later
needs correction, and the data inventory notes teams "cannot measure how much reused content
later requires correction." Any success criterion built on reducing correction rates needs this
measurement built into the pilot itself, since it does not already exist.

Scope boundaries should explicitly name the constraint that the CRM cannot be replaced during
the pilot, that the twelve-week window is fixed, and that the IT team can support only limited
custom code — these are client-side constraints, not consultant discretion. The definition of
done should reflect the constraint that a human must approve every external proposal: "done"
for this pilot cannot mean an autonomously sent proposal under any circumstance, and stating
that clearly closes off a misunderstanding before it happens. The scope-creep event, where the
sponsor asks to add automated pricing recommendations two weeks before the pilot ends, is a
direct test of whether the scope document did its job — a well-scoped engagement makes that
request visibly out of bounds rather than something to be quietly absorbed.

## Questions for reflection

- Rewrite the Northstar brief's request for "an AI assistant" as a single outcome statement.
  What would you need to ask the COO or Head of Sales to know whether you got it right?
- Which of Northstar's success criteria would be hardest to attribute cleanly to the
  intervention rather than to other factors, such as the extra attention a pilot naturally
  receives?
- What baseline data does the current process description not give you, and how would you
  capture it before the pilot begins rather than after?
- If the pilot succeeds against its stated definition of done, what would still be true that a
  reader might mistake for "ready for production"?
- How would you have written the scope document differently to make the mid-pilot request for
  automated pricing recommendations an obvious scope change rather than an ambiguous one?

## Common misconceptions

- A prototype is a small production system.
- Flexible scope is always client-friendly.
- Success means that stakeholders liked the demonstration.

## Summary

Outcomes, scope and success criteria exist to prevent an engagement from being judged by
whether something got built rather than whether it changed anything. An outcome statement
written before the solution keeps the later work accountable; a success criterion without a
baseline and an attribution plan produces claims rather than evidence; and a scope document that
only lists deliverables, without client obligations and a genuine definition of done, leaves the
engagement open to exactly the kind of quiet expansion Northstar's sponsor attempts two weeks
before the pilot ends.
