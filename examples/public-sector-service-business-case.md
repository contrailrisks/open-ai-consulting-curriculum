# Fairbridge Business Case Example

## Decision requested

Fund a limited pilot for AI-assisted classification and draft-response support for general
information and complaint requests only, excluding housing benefit and licensing decisions
that affect a citizen's entitlement.

## Baseline

The department receives around 2,200 requests a week and currently takes roughly three
weeks for a first substantive reply, against a ten-working-day statutory acknowledgement
target. Initial categorisation is frequently wrong, and misclassified requests can sit in
the wrong queue for days. The sample data is too small to estimate department-wide backlog
reduction; the pilot should collect direct classification accuracy and response-time data
before any wider claim is made.

## Cost categories

- Discovery and policy-rule curation
- Integration with the case-management system's intake queue
- Model and retrieval services
- Evaluation, including fairness testing across languages and channels
- Legal and appeals review of documentation requirements
- Supervisor and caseworker training
- Pilot support and monitoring

## Benefits

- Faster first response for general information and complaint requests
- Reduced misclassification and re-routing
- More consistent reference to current policy and eligibility rules
- Clearer documentation trail to support freedom-of-information responses and appeals

## Scenarios

- Conservative: classification accuracy improves modestly; caseworker review time increases
  during the pilot as staff check drafts more closely, offsetting some time savings.
- Expected: pilot demonstrates faster routing and consistent draft quality for the two
  in-scope categories, with supervisor sign-off maintained on every response.
- Downside: fairness evaluation finds accuracy gaps across languages or channels; scope
  narrows further or the pilot is paused pending remediation.

## Key assumptions

- Housing benefit and licensing requests remain fully out of scope for this phase because
  they affect citizen entitlements and require the appeal-path safeguards the pilot has not
  yet built.
- A human caseworker or supervisor reviews every drafted response before it is sent, for
  every category, during the pilot.
- The pilot works alongside the existing case-management system rather than replacing it.

## Risks

See `examples/public-sector-service-risk-register.csv`. Key risks are fairness gaps across
languages, over-reliance by caseworkers on drafted text, and inadequate documentation of
AI-assisted steps for appeal or freedom-of-information purposes.

## Measurement plan

See `examples/public-sector-service-evaluation-plan.md`. The pilot must report
classification accuracy overall and by language and channel, response-time change, and
supervisor-reported usefulness before any recommendation to extend scope.

## Recommendation

Proceed only with a bounded pilot limited to general information and complaint requests.
Do not include benefit or licensing decisions until an equivalent evaluation demonstrates
fairness across citizen groups and a documented human decision-maker and appeal path are in
place. Do not claim caseworker time savings as a budget justification until measured in the
pilot.
