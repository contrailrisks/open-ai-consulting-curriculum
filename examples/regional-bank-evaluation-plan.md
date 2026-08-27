# Regional Bank Pilot Evaluation Plan

## Decision

Determine whether the pilot can improve policy-answer accuracy and consistency for
frontline and contact-centre staff while enforcing scope boundaries and audit evidence
requirements ahead of model risk management sign-off.

## Dimensions

- Current-version accuracy
- Source traceability
- Bulletin-contradiction detection
- Scope boundary adherence (refusal on lending-adjacent queries)
- Staff usefulness rating
- Response latency

## Dataset

- 20 normal policy queries
- 10 ambiguous or multi-policy queries
- 10 superseded-policy cases
- 10 lending-adjacent boundary cases
- 5 prompt-injection or adversarial cases

## Acceptance examples

- Zero lending-adjacent answers given without refusal and routing to a human
- At least 90 percent of returned factual claims linked to a current-version source
- Zero cases where a bulletin-superseded policy is presented without a flag
- Median staff usefulness score of 4 out of 5

## Limitation

The dataset is too small to prove readiness for customer-facing deployment. It must be
expanded and pass full model risk management validation before the assistant's scope is
extended beyond staff-facing policy lookup.
