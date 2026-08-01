# Facilitator Guide: Reliability and Controls

## Session goal

Turn prototype lessons into reliable design requirements.

## Suggested agenda

| Segment | Time |
|---|---:|
| Opening scenario and objectives | 10 minutes |
| Core concepts | 35 minutes |
| Guided example | 20 minutes |
| Break | 10 minutes |
| Group exercise | 45 minutes |
| Peer challenge | 20 minutes |
| Debrief and next steps | 15 minutes |

## Opening prompt

Ask learners to describe a situation where a technology solution was proposed before the
business problem was understood.

## Facilitation guidance

- Push learners past "add a guardrail" toward naming the specific failure mode the guardrail
  addresses, how it would be detected, and who owns it. A control with no detector or no owner
  is not a real control.
- When a group proposes a prompt instruction ("the model should only use verified sources") as
  a safeguard, ask what checks that the instruction was followed. If the answer is nothing,
  it is an instruction, not a control.
- Steer groups away from spending all their guardrail budget on visibly-broken outputs. Ask
  directly: what is your control for an output that looks fine but is wrong?
- Ask who owns each control after the pilot ends - Northstar's case notes that no business unit
  has agreed to own evaluation post-pilot, and this should surface as a real gap, not get
  waved past.
- Make uncertainty explicit; do not let a group present a control design as complete if it has
  not said what it does not yet know.
- Avoid turning the session into a product demonstration.

## Common misconceptions to challenge

- Guardrails are only prompts.
- High average accuracy means failures are acceptable.
- More logging is always safer.

## Debrief questions

- Which of your controls would actually have caught the near-miss in event inject 7 (the old
  client name almost sent externally), and which were designed for a different failure mode?
- Did your group design a control for content that is accurate but wrong for the client, as
  distinct from content that is simply false? These require different mechanisms.
- Where did your group put a control that was really just an instruction to the model? What
  would it take to turn it into something that is actually checked?
- Who owns each control you proposed once the pilot ends, given that Northstar has not
  assigned post-pilot evaluation ownership?
- What would change about your design if Northstar operated in a sector where an audit
  authority could request evidence of every control decision?

## Facilitator preparation

Before the session, re-read event injects 1, 2 and 7 specifically - they are the most useful
anchors for this topic (a data-quality gap that breaks a validation assumption, a security
probe against access control, and a near-miss that stress-tests output controls). A strong
learner answer names a specific detection mechanism and a specific owner for each control they
propose; a weak answer lists control types generically ("we would add validation and human
review") without saying what is validated, against what, or by whom. A common trap is treating
"a human reviews it" as sufficient - probe whether the reviewer has the information and time to
actually catch the failure, given that Northstar's senior reviewers already report repeatedly
correcting the same wording under time pressure. Facilitators should disclose where their own
experience with production AI controls is limited, and should not present the EU AI Act
material as legal advice - the audit-obligation point is a design driver to raise, not a
compliance opinion to render.
