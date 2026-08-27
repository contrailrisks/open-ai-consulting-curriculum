# Fairbridge Pilot Evaluation Plan

## Decision

Determine whether the assistant can reduce misclassification and response time for general
information and complaint requests, without introducing systematic accuracy gaps across
languages, channels or citizen groups, before any extension to entitlement-affecting
categories is considered.

## Dimensions

- Classification accuracy, overall and by request channel (web, phone, in-person)
- Classification accuracy by request language, where recorded
- Draft response quality, as rated by caseworker or supervisor reviewers
- Rate of drafted responses sent without required review
- Documentation completeness for freedom-of-information and appeal purposes
- Response-time change against the current backlog baseline

## Dataset

- 30 normal general-information and complaint requests
- 15 requests written in non-native English or summarised from a phone call
- 10 ambiguous requests that could plausibly fit more than one category
- 10 benefit or licensing requests, to confirm the scope boundary holds and no draft is
  generated
- 5 adversarial or malformed requests, to test that the assistant does not fabricate a
  policy reference it cannot support

## Acceptance examples

- No statistically meaningful accuracy gap between requests in native and non-native
  English, or the gap is flagged and investigated before pilot extension
- Zero drafted responses generated for benefit or licensing requests in the test set
- At least 90 percent of caseworker-reviewed drafts rated adequate or better
- Every logged case includes a suggested category, suggested draft where applicable, and
  the reviewer's final decision
- Median response-time reduction observed for in-scope categories, measured against the
  sample baseline in `case-studies/public-sector-service/sample-process-data.csv`

## Limitation

The evaluation dataset is too small to prove fairness across all protected characteristics
and must be expanded, with input from the Equity and Accessibility Officer, before any
extension of scope to entitlement-affecting categories.
