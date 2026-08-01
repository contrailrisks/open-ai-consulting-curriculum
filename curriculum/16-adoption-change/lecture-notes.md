# Lecture Notes: Adoption and Change

## Introduction

Design adoption as part of the solution rather than a final communication task.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Change impact

AI may change tasks, decision rights, accountability and perceived job security. The most
consequential change is often the least discussed: accountability. When a draft used to be
entirely a junior consultant's work, responsibility for errors was clear. When a draft is
partly machine-generated, "who is accountable if this is wrong" becomes genuinely ambiguous
unless the organisation decides otherwise explicitly - and if it does not decide, people will
resolve the ambiguity themselves, usually by refusing to take on accountability they did not
agree to.

## Participation

Users and process owners should help shape the workflow, controls and evaluation criteria.
Participation late in a project - a demo followed by a feedback survey - is not the same thing
as participation early, when workflow and control decisions are still open. Late participation
produces polite feedback on a fait accompli; early participation produces the objections that
would otherwise surface as resistance after launch, when they are much more expensive to
address.

## Communication

Explain what the system does, does not do, why it is being introduced and how concerns are
handled. The "does not do" half is routinely skipped, and its absence is what drives both
over-trust (people assume it checks things it does not) and under-trust (people assume it is
meant to replace judgment it is not meant to replace). A specific, bounded description of scope
is more reassuring than an enthusiastic one.

## Training

Training should reflect each role's decisions, risks and responsibilities - a senior reviewer
approving a draft for external use needs different training from a junior consultant assembling
one, because they are exposed to different failure modes and hold different accountability. A
single generic training session for "everyone who touches the tool" usually under-serves both.

## Adoption measures

Track meaningful use, override patterns, exceptions, quality, support demand and user
confidence. Override patterns deserve particular attention as a diagnostic: a high override
rate might mean the system is genuinely unreliable, or it might mean users do not trust it yet
for reasons unrelated to actual quality - these require different responses, and conflating
them leads to fixing the wrong problem.

## Accountability as the central adoption problem

Resistance to AI tools is frequently framed as a skills or communication problem, and addressed
with more training or a better rollout email. Often the underlying issue is that the
organisation never decided who is accountable when the system contributes to an error, and
staff are behaving rationally in the absence of that decision. Naming this early - explicitly
stating what the human reviewer is accountable for, and what the organisation accepts as a
system limitation rather than a reviewer's oversight - resolves more resistance than any amount
of enthusiasm-building communication.

## Applying the ideas to Northstar

Event inject 4 makes the accountability problem concrete: senior consultants refuse to review
drafts because they believe the system, not they, should be responsible for accuracy. This is
not simply resistance to new technology - it is a rational reaction to an accountability
question Northstar has not answered. Northstar's approval process still requires a human to
approve every external proposal (see the case constraints), which means the organisation has,
in effect, already decided that a human is accountable; the gap is that this has not been
stated to the senior consultants as a decision, only implied by a process step. Junior
consultants' worry that automated drafting will be used to judge their productivity is a
separate, equally real change-impact issue: if draft quality becomes attributable to the
system rather than the person, but speed metrics are still attributed to the person, the
incentive structure is inconsistent, and staff will notice before management does. The CEO's
desire for visible progress "within the quarter" creates a specific risk here: a rollout driven
by executive urgency, without senior consultant participation in shaping the review workflow,
is exactly the pattern most likely to produce the resistance described in event inject 4 rather
than avoid it.

## Questions for reflection

- What would it take to resolve the accountability question behind event inject 4 - a policy
  statement, a change to the review workflow, or something else?
- How would you distinguish, for Northstar, an override rate that signals real quality problems
  from one that signals distrust unrelated to quality?
- What does Northstar's approval process (a human approves every external proposal) already
  imply about accountability, and has that implication been communicated to the people it
  affects?
- If junior consultants are worried about productivity judgment, what would a fair measurement
  approach need to separate?
- Given the CEO's pressure for quarter-level visible progress, what participation activities
  would you protect even under schedule pressure, and why?

## Common misconceptions

- Training is a one-time demonstration.
- Resistance is caused by a lack of AI knowledge.
- High login counts prove adoption.

## Summary

Adoption failures are usually accountability failures wearing a change-management disguise:
people resist tools when the organisation has not decided, and stated, who is responsible when
the tool contributes to an error. Northstar's event inject 4 shows this directly - senior
consultants are not confused about how to use a drafting assistant, they are declining to
accept accountability nobody has explicitly assigned to them. Early participation in shaping
workflow and controls addresses this more effectively than communication or training delivered
after the design is already fixed.
