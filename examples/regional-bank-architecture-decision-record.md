# ADR: Staff-facing policy retrieval assistant, no direct customer-facing generation in pilot

## Status

Accepted for pilot

## Context

Meridian wants frontline and contact-centre staff to confirm current policy quickly. The
policy repository and product terms-and-conditions library are maintained separately and
sometimes disagree, compliance bulletins are not linked to the documents they update, and
examiners have twice flagged inconsistent frontline answers. Any model-based tool must
also pass Meridian's model risk management (MRM) validation before production use, and
some staff enquiries edge into lending-adjacent territory that must remain human-owned.

## Decision

The pilot will index only the current, approved policy repository, the product
terms-and-conditions library and the compliance bulletin archive, with each document
carrying explicit version and effective-date metadata. Retrieval will surface only the
current version of a policy and will flag when a compliance bulletin has superseded the
underlying document. The assistant answers staff, not customers directly: it is presented
as a lookup aid for frontline and contact-centre staff, and any customer-facing response
still requires the existing supervisor review step before it is sent. The assistant will
refuse and route to a human any query that touches lending, underwriting or
individualised credit decisions.

## Alternatives considered

1. Build a customer-facing chatbot that answers policy questions directly.
2. Index the core banking and customer records system alongside policy content to allow
   account-specific answers.
3. Use keyword search across the policy repository without a language model.

## Consequences

Narrower scope keeps the pilot out of the core banking system's limited integration
surface and away from individualised customer data, reducing model risk and data
protection exposure, and directly addresses the examiner finding on inconsistent answers.
The pilot does not remove the manual supervisor review step for written customer
responses, and does not help with account-specific questions, which remain unsolved.

## Validation

Test with superseded-policy prompts, bulletin-contradiction prompts and lending-adjacent
boundary prompts to confirm the assistant declines and routes to a human rather than
answering. Include these cases in the evaluation dataset required before MRM sign-off.
