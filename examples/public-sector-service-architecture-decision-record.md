# ADR: Scope-limited classification and draft-response assistant for citizen requests

## Title

Classification and draft-response assistant limited to non-entitlement request categories

## Status

Accepted for pilot

## Context

Fairbridge wants to reduce misclassification and backlog for citizen requests. Some request
categories, such as housing benefit and licensing, affect a citizen's entitlement and carry
a statutory right of appeal that requires a clear human decision-maker. The department's
case-management system is fifteen years old with limited integration capacity, and IT
support is a small shared team.

## Decision

The pilot will classify incoming requests and draft responses only for general information
and complaint categories, where no entitlement decision is made. Benefit and licensing
categories will still be classified by the assistant for routing purposes only, with the
suggested category clearly marked as unverified and no drafted response generated. Every
drafted response, in any category, requires caseworker or supervisor sign-off before
sending, and the system logs its suggested category, suggested draft, and the reviewer's
final decision for every case it touches.

## Alternatives considered

1. Apply the assistant to all request categories, including benefit and licensing
   decisions, from the start of the pilot.
2. Build a fully custom integration into the case-management system before piloting
   anything.
3. Use the assistant only for classification, with no draft-response generation at all.

## Consequences

### Positive

- Limits the pilot's exposure on entitlement-affecting decisions while still addressing the
  most common source of delay: misrouted general and complaint requests.
- Keeps a documented human decision-maker for every category, satisfying the appeal-path
  constraint without waiting for a full fairness evaluation of entitlement decisions.
- Avoids deep integration work the small IT team could not support on the pilot timeline.

### Negative

- Does not address the categories with the largest reported documentation gap for appeals
  and freedom-of-information requests.
- Caseworkers handling benefit and licensing requests see only a routing suggestion, not a
  drafting benefit, which may limit visible time savings in those queues.

### Risks

- Caseworkers may over-trust the unverified category suggestion even for entitlement
  requests; review guidance must state clearly that it is routing input only.
- Logged suggestion-and-decision records must be retained and structured well enough to
  answer a freedom-of-information request about how the tool was used.

## Validation

Test the scope boundary directly: submit sample benefit and licensing requests and confirm
no drafted response is generated, only a marked routing suggestion. Include mixed-category
and ambiguous requests in the evaluation dataset described in
`examples/public-sector-service-evaluation-plan.md`.

## Review date

End of pilot budget cycle.

## Related decisions

Scope may extend to benefit and licensing drafting only after a dedicated fairness
evaluation and an agreed appeal-path design for AI-assisted steps in those categories.
