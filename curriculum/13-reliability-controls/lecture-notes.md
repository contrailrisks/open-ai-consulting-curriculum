# Lecture Notes: Reliability and Controls

## Introduction

Turn prototype lessons into reliable design requirements.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Failure-mode analysis

Ask how the system can fail, how the failure is detected and what impact follows. A useful
discipline is to separate three failure classes: the system produces an output that is wrong
but plausible (the dangerous case, because nothing looks broken), the system produces an
output that is visibly broken (annoying but safe, because someone will notice), and the
system silently does nothing when it should have acted (easy to miss because there is no
error to see). Most guardrail effort in early AI deployments goes toward the second class,
which is the least dangerous. The first class - confident, fluent, wrong - deserves the most
attention because it passes casual review.

For each failure mode, ask three questions in order: how would we detect this, who would
notice it, and what happens if nobody does for a week. A failure mode with no plausible
detector is not a residual risk to accept, it is a design gap.

## Validation and guardrails

Controls may include schema validation, source checks, allowlists, thresholds, policy checks
and human approval. It helps to separate controls by where they sit: input controls limit
what reaches the model (allowed sources, permitted document classes), output controls check
what the model produces before it is used (does every claim trace to a retrieved source, does
the draft reference only entities present in the retrieved evidence), and process controls
govern what happens around the model (who can approve, what is logged, what triggers escalation).
A common design mistake is to put all the weight on the prompt - asking the model to "only use
verified information" - which is an instruction, not a control, because nothing checks whether
it was followed.

## Abstention and fallback

A safe system may decline, ask for clarification, route to a human or use a conventional
process. Abstention only works as a safety mechanism if it is cheap and low-status for the
user - if declining to answer creates more work or looks like failure, people will route
around it rather than accept it. Fallback paths should be designed with the same care as the
primary path, because a system that is only reliable when everything goes right is not reliable.

## Observability

Logs, traces, metrics and evaluation results should support diagnosis without exposing
unnecessary data. Observability serves two different audiences with different needs:
engineers debugging a specific failure need enough detail to reproduce it, while auditors and
risk owners need enough of a trail to reconstruct what happened without needing the original
content. Designing logging for the second audience early avoids a redesign later, when a
regulator, client or internal audit asks for evidence the system was never built to retain.

## Operational ownership

Every control needs an owner, trigger, response and review cycle. A control without a named
owner tends to decay silently: thresholds go untuned, alerts get muted, and the control is
still listed in the design document long after it stopped functioning in practice.

## Reliability controls and audit obligations

Reliability engineering and compliance are not the same activity, but they increasingly share
requirements. Frameworks that regulate higher-risk AI systems, including the EU AI Act, expect
logging sufficient to reconstruct system behaviour and evidence of human oversight for systems
that affect people materially. In practice this means a control built for operational reasons -
an audit trail that lets you diagnose why a draft was wrong - can often satisfy a compliance
requirement with little extra work, provided it was designed with retention and reconstruction
in mind from the start. Consultants should treat this as a design input, not an afterthought:
retrofitting an audit trail after a system is live is considerably more expensive than building
one control that serves both purposes.

## Applying the ideas to Northstar

Northstar's proposal library has no reliable approval status for roughly a third of its
content (event inject 1). Any control that assumes "retrieved content is approved content" is
already broken on day one - this is a case where the validation control (checking source
status before reuse) matters more than the drafting quality of the model. The CISO's stated
concern about prompt injection and unauthorised access to restricted client folders maps
directly onto input controls: what can the retrieval layer see, and does access follow the
same project-based permissions that already govern the delivery repository, or does the AI
system quietly bypass them. The near-miss described in event inject 7 - a draft nearly sent
externally with an old client's name still in it - is a textbook case for an output control:
a check that every named client and commercial term in a draft matches the current opportunity
record, not a review step that relies on a tired senior reviewer catching it visually at
9pm before a deadline. Consider who owns that control if it existed: the case notes that no
business unit has yet agreed to own model evaluation after the pilot, which means an output
control built during the pilot has no obvious home once the pilot ends. Finally, the Head of
Delivery's concern that reused content may be "accurate but inappropriate for a new client" is
a failure mode that a source-check control will not catch on its own, because the content may
be entirely true - the failure is contextual fit, not factual error, and needs a different
kind of check (client and engagement matching) than a factual-accuracy check would.

## Questions for reflection

- For the Northstar near-miss in event inject 7, would a schema or allowlist control have
  caught it, or does it require a check that understands business context?
- Which of Northstar's current pain points (see the proposal process pain points) are actually
  reliability failures wearing a productivity disguise?
- If nobody owns model evaluation after the pilot, what happens to a control that depends on
  an owner reviewing threshold breaches?
- Which Northstar failure mode would be dangerous precisely because it looks fine on the
  surface - a wrong-but-plausible output rather than a visibly broken one?
- What would you log about a Northstar proposal draft if you needed to reconstruct, six months
  later, why a specific claim was included?

## Common misconceptions

- Guardrails are only prompts.
- High average accuracy means failures are acceptable.
- More logging is always safer.

## Summary

Reliability is a property of the whole system - model behaviour, validation, fallback paths,
observability and ownership together - not a property of the model alone. The most dangerous
failures are the ones that look correct, which is why validation should target plausible-but-
wrong outputs specifically rather than relying on visible breakage to trigger review. Controls
that are well designed for operational diagnosis usually also satisfy audit and oversight
requirements, so it is worth designing the audit trail once rather than twice.
