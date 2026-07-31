# Lecture Notes: AI Evaluation

## Introduction

Define and test what working means for the selected use case.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Evaluation questions

Evaluation begins with the decisions the organisation needs to make, not with a generic benchmark.

## Test dataset

The dataset should include normal, difficult, edge, failure and adversarial cases.

## Evaluation methods

Deterministic checks are suitable for exact requirements. Human and model-based reviews can assess qualities such as relevance or completeness, with known limitations.

## Thresholds

Thresholds should reflect business impact, review capacity and error asymmetry.

## Regression and drift

Evaluation should continue after changes to models, prompts, data or workflows.

## Applying the ideas to Northstar

When working on the Northstar case:

1. Start with the evidence supplied in the case pack.
2. Mark assumptions clearly.
3. Avoid inventing data simply to complete a template.
4. Record open questions.
5. Prefer the simplest intervention that can achieve the intended outcome.
6. Consider the people who operate, review and are affected by the system.
7. Explain how the decision could be revised if new evidence appears.

## Questions for reflection

- What could make the recommendation wrong?
- Which stakeholder has the most relevant missing information?
- Which part of the design is deterministic and which part is probabilistic?
- How would the decision change in a more regulated or higher-impact context?
- What evidence would justify moving to the next stage?

## Common misconceptions

- One score captures overall quality.
- Model-based evaluation is objective.
- A passed pilot test removes the need for monitoring.

## Summary

The value of this lecture is not the template alone. It is the discipline of connecting
the business problem, available evidence, technical design, risk and ownership.
