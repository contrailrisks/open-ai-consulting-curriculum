# Lecture Notes: Business Process Discovery

## Introduction

Map how work actually happens before proposing technology.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Current state

The current state should show triggers, activities, decisions, handoffs, exceptions and outputs. A trigger is the event that starts the process (a request arriving by email or web form, for instance); activities are the steps performed; decisions are the points where the path branches based on a judgement or a rule; handoffs are the points where responsibility moves from one person or team to another, which is disproportionately where delay and information loss occur; exceptions are cases that deviate from the standard path; outputs are what the process actually produces and delivers. A process map that only shows the "happy path" — the sequence that works when nothing unusual happens — is not a current-state map, it is an idealised one, and designing an AI intervention against an idealised map is a common source of pilots that work in the demo and fail in production.

## Visible and invisible work

Important work often lives in spreadsheets, inboxes, personal notes and informal approvals — the parts of a process that never made it into a documented procedure because someone built a workaround and it stuck. This invisible work is frequently where the actual quality control happens: a senior reviewer's private checklist, an informal habit of double-checking a particular field, a personal folder of "known good" reference documents that colleagues quietly borrow from. Discovery that relies only on the documented process description will miss this work entirely, and any AI system designed without accounting for it risks either duplicating effort that already exists informally, or removing a safeguard nobody thought to write down.

## Process evidence

Time, volume, error and rework data should be collected where possible rather than estimated casually, because casual estimates are systematically biased in predictable ways: people tend to recall the typical case, not the full distribution, and they tend to underestimate how often they personally create rework for others. Good process evidence distinguishes a single-point estimate ("proposals take about a day") from a range or distribution ("thirty minutes for straightforward reuse, up to several hours when the right prior document cannot be found"), because the range is what actually determines whether a proposed intervention will help the typical case, the worst case, or neither.

## Exceptions

Rare but high-impact exceptions often determine whether an AI workflow is safe and useful, because an exception is exactly the situation a generative or predictive system is least equipped to handle reliably — it is, by definition, underrepresented in whatever pattern the system has learned or whatever content it retrieves. A process redesign that improves the average case while leaving exceptions unhandled can look successful on aggregate metrics while quietly making the worst outcomes worse, because the exceptions that used to get careful manual attention now get the same fast, uniform treatment as everything else.

## Baseline

A baseline enables later comparison and prevents unsupported claims of improvement. Without a documented baseline captured before an intervention, any later claim of improvement is unfalsifiable — there is no way to know whether things actually got better or whether recollection of the "bad old days" has simply become exaggerated. A credible baseline states the metric, the measurement method, the time period and the known limitations of the data, so that a comparison after the intervention is measuring the same thing the same way.

## Applying the ideas to Northstar

Northstar's ten-step proposal process in current-process.md is a genuine current-state description, not an idealised one — it already names handoffs (sales manager to proposal lead, lead to subject-matter experts, lead to senior reviewer) and an exception path (step 9, legal or security review "for selected opportunities"). Applying this module means treating that document as the starting evidence, then probing where the visible process likely hides invisible work: the case notes that "reuse of previous content is informal" and that subject-matter experts provide input "by email or comments" — both are signs of invisible work that a process map alone will not fully capture, and a thorough discovery would go looking for the personal habits and workarounds sitting behind those two lines.

Process evidence in the Northstar case is explicitly a range, not a point estimate: search "takes between 30 minutes and several hours." A learner applying this module should treat that range as the more informative number, not the midpoint — because a design that only helps the thirty-minute case does nothing for the several-hour case, which is likely where the real cost sits. Event inject 1 (35 percent of proposals with no recorded approval status) is a direct example of process evidence surfacing during discovery that contradicts an assumed baseline of "the process mostly works as documented."

Exceptions are where several of Northstar's stated risks concentrate. Step 9's selective legal or security review is exactly the kind of exception path a generative drafting tool could inadvertently bypass if it is not explicitly wired to detect which opportunities need it. Event inject 7 — an old client name nearly sent in a live proposal — is a concrete instance of an exception (content requiring removal for a new client) that a system optimised for the average case would be poorly positioned to catch.

Baseline discipline connects directly to the Finance Director's stated position: they will not "accept assumed time savings as cash savings." That stakeholder is, in effect, demanding exactly the baseline rigour this module teaches — a documented pre-intervention measurement of time, volume, error and rework, not a recollection offered after the fact. A discovery effort that skips baselining is handing the Finance Director nothing to evaluate the pilot against, twelve weeks in, when the constraint requires "useful evidence" by then.

## Questions for reflection

- Which step in Northstar's ten-step proposal process is most likely to hide invisible work that the documented description does not show?
- Given that search time ranges from thirty minutes to several hours, what would a design need to do differently to help the several-hour cases rather than only the easy ones?
- What specific baseline measurements would you want recorded before a Northstar pilot begins, so that a twelve-week evidence claim is credible to the Finance Director?
- Which exceptions in the current process (selective legal/security review, content requiring removal for a new client) are most likely to be mishandled by an AI system tuned to the average case?
- If event inject 1 (35 percent of proposals with no approval status) turned up during your own discovery, how would it change your view of what "the current process" actually is?

## Common misconceptions

- The documented process is the real process.
- Average handling time describes every case.
- Exceptions can be handled after launch.

## Summary

A trustworthy current-state map shows triggers, activities, decisions, handoffs and exceptions, not just the idealised happy path, and it must account for the invisible work — spreadsheets, inboxes, informal habits — that documented procedures routinely omit. Process evidence should be collected as ranges and distributions rather than single estimates, because averages hide exactly the variation and rare-but-high-impact exceptions that determine whether an AI intervention is safe. A documented baseline, captured before any intervention, is what turns a later claim of improvement from an assertion into evidence.
