---
marp: true
paginate: true
title: "Lecture 14: AI Evaluation"
---

# AI Evaluation

Define and test what working means for the selected use case.

---

## Learning objectives

- Create a representative evaluation dataset.
- Combine deterministic, model-based and human review.
- Set acceptance thresholds and document trade-offs.
- Use evaluation results to guide iteration.

---

## Evaluation questions

Evaluation begins with the decisions the organisation needs to make, not with a generic benchmark.
---

## Test dataset

The dataset should include normal, difficult, edge, failure and adversarial cases.
---

## Evaluation methods

Deterministic checks are suitable for exact requirements. Human and model-based reviews can assess qualities such as relevance or completeness, with known limitations.
---

## Thresholds

Thresholds should reflect business impact, review capacity and error asymmetry.
---

## Regression and drift

Evaluation should continue after changes to models, prompts, data or workflows.

---

## Northstar workshop

Create an evaluation plan, dataset and initial results for the Northstar prototype.

---

## Expected outputs

- `Evaluation-Plan.md`
- `Evaluation-Dataset.csv`
- `Evaluation-Results.csv`

---

## Review questions

- What evidence supports the decision?
- What remains uncertain?
- What could fail?
- Who owns the next decision?
- What should not be automated?
