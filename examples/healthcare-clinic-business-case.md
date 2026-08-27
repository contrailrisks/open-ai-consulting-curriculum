# Healthcare Clinic Business Case Example

## Decision requested

Fund a bounded, single-site pilot for AI-assisted patient message triage support
(summary plus suggested priority flag), with mandatory clinician or duty nurse review
before any response reaches a patient.

## Baseline

The sample process data covers only 10 messages, too small to establish a reliable
baseline false-negative or misclassification rate. Two of the ten sampled messages,
including one urgent-clinical case, were recorded as not resolved correctly, which is
suggestive but not sufficient evidence on its own. The pilot should collect real
triage-timing and review-outcome data rather than extrapolate from this sample.

## Cost categories

- Clinical oversight time (nurse or clinician review of every suggested priority)
- Integration with the existing EHR, without replacing or bypassing it
- Data protection and consent review for the vendor and patient message content
- Model and hosting services, including a business-associate or data-processing
  agreement review
- Evaluation, including a purpose-built safety test set
- Front-line staff training (currently none exists)
- Pilot governance and monitoring ownership

## Benefit categories

- Faster identification of likely-urgent messages within the duty nurse queue
- Fewer near-miss delays on time-critical messages
- More consistent triage judgement across shifts and sites
- A documented audit trail for every message the tool touches, including those it
  scores low priority

## Recommendation

Proceed only with a bounded, single-site pilot in which AI output is a suggestion, never
a decision, and no response reaches a patient without review by a qualified clinician or
duty nurse. Do not claim staff time savings until they are measured during the pilot;
Finance has stated it will not accept assumed savings as budget justification.
