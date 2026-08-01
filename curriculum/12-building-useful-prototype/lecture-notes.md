# Lecture Notes: Building a Useful Prototype

## Introduction

Build a narrow prototype that tests the most important assumptions.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Prototype purpose

A prototype should test specific business, data, workflow or usability assumptions — named
explicitly before building starts, not discovered afterward by looking at what got built. "Will
retrieval over the proposal library return content good enough that a senior reviewer accepts it
with light editing" is a testable assumption. "Show that AI can help with proposals" is not a
testable assumption; it is a mission statement, and a prototype built to satisfy a mission
statement can succeed at almost anything and prove almost nothing. The discipline of this module
is writing the assumption down as a falsifiable statement before the first line of the prototype
exists.

A useful check: for each assumption you plan to test, write down in advance what result would
count as a failure. If you cannot describe what failure would look like, the assumption is not
specific enough to test yet.

## Minimal implementation

Use the smallest implementation that can produce evidence about those assumptions. Minimal does
not mean careless — it means every piece of complexity in the prototype should trace back to one
of the named assumptions. If the assumption under test is about retrieval quality, the prototype
needs a real retrieval layer over real (or realistically representative) content, but it does not
need a polished interface, authentication beyond what safety requires, or support for edge cases
outside the test scenario. Conversely, if the assumption under test is about whether users will
actually adopt the tool in their daily workflow, a technically minimal backend paired with a
genuinely usable interface may be the right allocation of effort — usability is not always the
part to cut.

The common failure in the other direction is building impressively but testing nothing: a
prototype with a polished chat interface, custom branding and smooth animations that has never
been pointed at real, messy production data has tested the interface designer's skill, not the
assumption that matters.

## Integration

Even a prototype should make data sources, credentials and external dependencies visible,
documented and reviewed — not necessarily production-grade, but never invisible. A prototype
that reaches into a live system using a shared credential nobody tracked, or that copies
confidential content into a personal or unmanaged tool for convenience, has created a real risk
regardless of the word "prototype" in its name. Security and data-handling requirements do not
pause because something is labelled a pilot.

## Validation

Structured outputs and deterministic checks reduce ambiguity and enable evaluation. A prototype
whose output is free-form prose is hard to evaluate consistently — two reviewers may disagree
about whether a given draft is "good." Where possible, design the prototype to produce output
that can be checked against something concrete: did it correctly cite its source, did it flag
uncertainty where the underlying content was itself uncertain, did it stay within the length and
structure a reviewer expects. These checks do not replace human judgement, but they narrow what
the human has to judge.

## Production gap

Document what remains missing in security, resilience, monitoring, support and governance. This
is not an optional appendix — it is often the single most valuable deliverable of a prototype
phase, because it tells the client and the consultant exactly what stands between "this worked in
a controlled pilot" and "this can run unsupervised in production." A prototype report that
declares success without a named production gap is not more finished; it has simply not looked
for its own limitations.

## Applying the ideas to Northstar

The twelve-week constraint stated in the case is itself a forcing function for this module: it
rules out building anything close to a full system and makes naming the one or two assumptions
that matter most non-optional. A Northstar prototype cannot test everything about proposal
drafting in twelve weeks — it has to choose. A reasonable choice, given the case evidence, is to
test the assumption most directly tied to the COO's and Head of Sales's stated interest: can
retrieval over the proposal library and delivery repository produce draft content that a senior
reviewer accepts with materially less correction than today's copy-paste process. That is
falsifiable and directly measurable against the current process's own baseline problem —
reviewers "repeatedly correct the same wording."

Minimal implementation, for this case, does not mean skipping permission-aware access, because
the delivery repository's project-varying access and the CISO's concern about confidential
content are not edge cases to defer — they are close to the core of what could go wrong first.
This is exactly what the security event inject tests: a user probing whether the prototype will
reveal restricted client folder content. A prototype that cut this corner to save time would be
minimal in the wrong dimension.

Integration constraints are explicit in the case: the CRM cannot be replaced during the pilot,
and the IT team has limited capacity for custom code, which argues for the prototype connecting
to existing systems through supported, documented means rather than a bespoke integration nobody
but the original builder understands. The incident event inject — an old client name nearly sent
externally in a draft — is a concrete illustration of why validation matters here specifically:
a deterministic check for residual references to superseded client names is a plausible, cheap,
high-value validation step directly motivated by this case, not a generic best practice.

The production gap for a Northstar prototype should explicitly address what the case flags as
already missing: nobody currently owns model evaluation after the pilot, the finance team has not
yet accepted a business case beyond "assumed time savings," and reviewer time may not actually
decrease if reviewers check AI-generated content more carefully than human-drafted content — which
is exactly what one of the case's own event injects describes happening during the pilot. A
prototype report that is silent on this possibility, rather than testing for it, has missed one of
the case's most realistic risks.

## Questions for reflection

- What is the one assumption a twelve-week Northstar prototype should be built to test, and what
  result would count as that assumption failing?
- Which part of a Northstar prototype would you refuse to cut for time, even under the
  twelve-week constraint, and why does that part matter more than polish or coverage?
- How would you validate, in a way a senior reviewer could trust quickly, that a draft does not
  contain a residual reference to a superseded client — directly motivated by the incident event
  in the case?
- What does your prototype's production gap say about who owns model evaluation after the pilot
  ends, given the case states no business unit currently does?
- If reviewer time increased rather than decreased during the pilot, as one of the case's events
  describes, would your prototype's design have detected that, or only discovered it anecdotally?

## Common misconceptions

- A polished interface proves business value.
- Prototype shortcuts can remain undocumented.
- Using a large model compensates for weak workflow design.

## Summary

A prototype earns its value by testing a small number of named, falsifiable assumptions with the
smallest implementation that can produce real evidence about them — not by demonstrating
technical capability in general. For Northstar, the twelve-week window forces a genuine choice
about what to test first, and the case's own data-quality, security and adoption risks point
toward specific validation steps rather than generic ones. The production gap the prototype
leaves behind — what is still missing before this could run unsupervised — is as much a
deliverable of this phase as the prototype itself.
