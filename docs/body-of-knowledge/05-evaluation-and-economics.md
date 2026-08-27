# Knowledge Area 5: Evaluation and Economics

## Definition and purpose

Evaluation and Economics covers the methods a practitioner uses to determine whether a built
AI system actually works and whether it is actually worth what it costs. These are treated as
one knowledge area because the two questions are entangled in practice: a system's operating
cost cannot be estimated without knowing how much human review its outputs require, and that
review requirement is itself a product of how rigorously the system was evaluated. Evaluation
supplies the evidence that a system meets a defined quality bar; economics supplies the
evidence that meeting that bar is worth the resources it consumes. Neither is a one-off gate
passed before launch — both require repeated, disciplined measurement against a baseline that
was set with visible, challengeable assumptions.

A competent AI consultant needs this knowledge area because clients, sponsors and oversight
bodies routinely ask two blunt questions of any AI initiative: does it work, and does it pay
off. Answering either question with a single confident number, unsupported by visible
arithmetic or a stated decision it is meant to inform, is a common and consequential failure
mode in AI consulting engagements. This knowledge area equips a practitioner to design
evaluation and economic analysis that survives challenge from a sceptical stakeholder — a
Finance Director, a risk committee, or an independent reviewer — rather than analysis that
merely looks rigorous.

## Scope

**In scope:**

- Designing evaluation datasets, methods and thresholds for a specific AI use case
- Distinguishing capability evaluation (does the system work) from monitoring (is the system
  still working)
- Combining deterministic checks, model-based review and human review, and understanding the
  limitations of each
- Detecting and responding to regression and drift after changes to models, prompts, data or
  workflows
- Building a baseline cost model with transparent, challengeable assumptions
- Modelling operating costs, including the recurring cost of human review
- Categorising and monetising benefits (capacity, cycle time, quality, revenue, risk), and
  recognising which categories are hardest to quantify credibly
- Building conservative, expected and optimistic scenarios that show genuine uncertainty
- Measuring realised value against baseline and forecast after deployment, on a fixed cadence

**Out of scope:**

- Designing and building the AI system itself, including architecture, prompting, retrieval
  and reliability controls — this belongs to Knowledge Area 4 (Architecture, Reliability and
  Controls); evaluation tests what KA4 produced, it does not produce it
- Defining the business problem, use case and success criteria that evaluation and economics
  are measured against — this belongs to the earlier discovery and opportunity-assessment
  knowledge areas
- Using evaluation and economic evidence to drive organisational adoption, training and change
  management, or to run ongoing production operations, monitoring and incident response — this
  belongs to Knowledge Area 6 (Adoption and Operations); KA5 produces the evidence, KA6 acts on
  it operationally and organisationally
- Legal, contractual and regulatory compliance requirements, which are addressed in the
  governance and risk knowledge areas, even where a compliance failure would itself carry a cost

## Topics

### 5.1 AI Evaluation

**Definition**

AI evaluation is a structured method for measuring whether a system meets use-case-specific
requirements. A competent evaluation design starts from the decision the result is meant to
inform — ship, hold, roll back or escalate — and from who is mandated to act on it, rather than
from a generic benchmark or an off-the-shelf metric.

**Key concepts**

- The distinction between capability evaluation (does the system work — a question answered
  once per version) and monitoring (is the system still working — a question answered
  continuously); designing only the former and calling it complete is a common gap
- A representative evaluation dataset covering normal, difficult, edge, failure and adversarial
  cases; a dataset that a system could pass by copying its single most common past output is
  not testing anything
- The provenance problem: pulling a dataset from historical outputs inherits whatever quality
  bar already produced those outputs, including any inconsistency in that bar
- Shared failure-mode analysis between evaluation design and reliability/control design, so the
  two activities probe the same known weaknesses rather than being developed independently
- Three evaluation methods and their limitations: deterministic checks (best for exact,
  checkable requirements), human review (assesses judgement-dependent qualities but is slow,
  expensive and inconsistent without a calibrated rubric), and model-based review (fast and
  consistent but can share the blind spots of the system it is evaluating and tends to reward
  fluency over correctness)
- Setting thresholds based on business impact, review capacity and error asymmetry, rather than
  treating a single pass-rate percentage as inherently good or bad
- Error asymmetry: false positives and false negatives frequently carry different consequences
  (for example, a fabricated claim reaching a client versus a useful precedent being missed) and
  should not automatically share a threshold
- Regression and drift discipline: model updates, prompt edits and data changes can silently
  shift behaviour outside previously tested cases; keeping the evaluation dataset and thresholds
  as an artefact independent of the system makes re-running evaluation routine rather than a new
  project

**Competency statements**

Foundation level — a practitioner should be able to:

- Define evaluation and distinguish capability evaluation from ongoing monitoring
- Explain why deterministic checks, human review and model-based review each have different
  strengths and blind spots
- Identify the five categories of case an evaluation dataset should include (normal, difficult,
  edge, failure, adversarial)
- Identify the risk of building an evaluation dataset from unvetted historical outputs
- Explain why a single aggregate quality score can obscure meaningful differences in system
  behaviour

Practitioner level — a practitioner should be able to:

- Design an evaluation plan that names the specific decision the result will inform and the
  person mandated to act on it
- Construct a defensible evaluation dataset from a messy or partially unlabelled real-world data
  source, including a documented decision on how to treat unlabelled or ambiguous records
- Select an appropriate mix of deterministic, human and model-based methods for a given set of
  quality dimensions, and justify the choice for each dimension
- Set thresholds that reflect business impact and treat false positives and false negatives
  according to their actual, differing costs
- Design a regression discipline that specifies what change would trigger a re-run of
  evaluation, and confirm that trigger exists in the client's actual workflow, not only on paper

**Common pitfalls**

- Treating one score as capturing overall quality
- Treating model-based evaluation as objective
- Treating a passed pilot test as removing the need for ongoing monitoring
- Building an evaluation dataset from historical outputs without addressing inconsistent or
  unknown provenance in that history
- Designing evaluation and reliability controls as two independent activities instead of sharing
  a failure-mode list
- Applying the same threshold to errors with materially different costs

### 5.2 AI Economics and Business Impact

**Definition**

AI economics and business impact is the discipline of building a credible economic model for
an AI initiative and distinguishing forecast benefit from realised value. A credible model
shows its arithmetic — the inputs behind a baseline and a forecast — rather than presenting a
conclusion that cannot be independently challenged.

**Key concepts**

- Baseline economics built from transparent, decomposed assumptions (volume, labour hours by
  role, loaded cost per hour, delay, rework, error and opportunity cost) rather than a single
  hopeful number
- Operating cost categories beyond model usage: infrastructure, integration, review,
  monitoring, support and failure costs; model usage is typically the smallest and most visible
  line item, which makes it a poor proxy for total operating cost
- Human review cost as a recurring operating cost, not a one-off transition cost — and one that
  can grow over time if reviewers become more cautious rather than less, as demonstrated by
  Northstar's event inject 5 (rising review time as reviewers checked AI-generated content more
  carefully than they had checked manually drafted content)
- Benefit categories — capacity release, cycle-time reduction, quality improvement, revenue
  support, risk reduction — and their differing ease of monetisation: cycle-time reduction is
  directly observable, while capacity release only becomes a cash benefit if freed time is
  deliberately redeployed through a management decision, not merely measured with a stopwatch
- Quality improvement and risk reduction as the benefit categories hardest to quantify credibly,
  and therefore the ones most tempting to inflate; treating them as narrative evidence rather
  than invented line-item dollar values
- Sensitivity modelling using conservative, expected and optimistic scenarios, where the
  conservative case is built from the least favourable defensible input on each assumption, not
  the expected case shaded down by a fixed percentage
- Realised value measurement: comparing actual post-deployment outcomes to the baseline and
  forecast, on a fixed cadence, using the same definitions used in the forecast — the point at
  which most economic cases fail is not forecasting but the absence of this re-measurement
- The distinction between what a fixed-length pilot window can prove and what it can only
  suggest: a pilot may be long enough to observe cycle-time and review-time shifts while being
  too short to establish a stable adoption pattern or a true quality trend

**Competency statements**

Foundation level — a practitioner should be able to:

- Explain why time saved in one part of a process does not automatically become cash saved
- List the operating cost categories beyond model usage that a credible business case must
  include
- Distinguish forecast benefit from realised value and explain why each requires a different
  form of evidence
- Explain why capacity release requires a redeployment decision before it can be counted as a
  cash benefit
- Identify why quality improvement and risk reduction are harder to monetise credibly than
  cycle-time reduction

Practitioner level — a practitioner should be able to:

- Build a baseline cost model with decomposed, challengeable assumptions that a sceptical
  stakeholder can dispute input by input
- Model human review time as a variable that can increase as well as decrease post-deployment,
  and trace the effect of that increase through both the operating-cost and benefit sides of a
  business case
- Construct a genuinely conservative scenario built from the least favourable defensible
  assumption per input, distinct from a discounted version of the expected case
- Design a realised-value measurement plan that uses the same definitions as the original
  forecast and specifies a fixed re-measurement cadence
- Judge what a fixed-length pilot can credibly demonstrate versus what must be presented as
  forecast only, and communicate that distinction to a funding decision-maker

**Common pitfalls**

- Assuming time saved always becomes cash saved
- Treating model cost as the main operating cost
- Claiming ROI is proven before deployment
- Presenting a conservative case that is only a percentage discount on the expected case
- Counting capacity release as a cash benefit with no redeployment decision behind it
- Never re-measuring realised value against the original forecast after go-live

## Relationship to other knowledge areas

Knowledge Area 5 evaluates what Knowledge Area 4 (Architecture, Reliability and Controls) built,
against the outcomes and success criteria that earlier discovery and opportunity-assessment
work promised. It does not design the system under test, and it does not decide the business
problem the system is meant to solve — it produces the evidence that the system meets its
quality bar and that meeting that bar is economically justified. That evidence then feeds
directly into Knowledge Area 6 (Adoption and Operations): evaluation thresholds and regression
triggers become the basis for ongoing production monitoring, and the business case, including
its conservative scenario and realised-value plan, becomes the basis for adoption decisions,
redeployment of freed capacity, and go/no-go calls beyond the pilot. Where evaluation and
economics answer "does it work and is it worth it," Knowledge Area 6 answers "how do we run it
and get the organisation to use it."

## Curriculum mapping

| BoK topic | Curriculum module(s) | Key templates |
|---|---|---|
| 5.1 AI Evaluation | [Lecture 14: AI Evaluation](../../curriculum/14-ai-evaluation/README.md) | [Evaluation Plan](../../templates/evaluation/evaluation-plan.md), [Evaluation Dataset](../../templates/evaluation/evaluation-dataset.csv), [Evaluation Results](../../templates/evaluation/evaluation-results.csv) |
| 5.2 AI Economics and Business Impact | [Lecture 15: AI Economics and Business Impact](../../curriculum/15-ai-economics-impact/README.md) | [AI Business Case](../../templates/economics/ai-business-case.csv), [Executive Business Case](../../templates/economics/executive-business-case.md) |

## References

- **OpenAI Evals (openai/evals, GitHub).** https://github.com/openai/evals — an open-source
  framework and benchmark registry for evaluating LLMs and LLM-based systems, useful as a
  concrete example of combining deterministic checks with model-graded evaluation.
- **"Reduce hallucinations" (Claude Docs, Anthropic).** https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
  — official guidance on grounding and verification techniques relevant to building an
  evaluation dataset that tests for factual failure modes.
- **OWASP Top 10 for LLM Applications (2025 edition).** https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/
  — a checklist of failure categories an evaluation dataset should deliberately probe for, not
  just the happy path.
- **"The State of AI in 2025: Agents, Innovation, and Transformation" (McKinsey & Company,
  2025).** https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai —
  survey-based data on the gap between AI adoption and measured EBIT impact, directly relevant
  to distinguishing forecast benefit from realised value.
- **"Hidden Technical Debt in Machine Learning Systems" (D. Sculley et al., Google, NeurIPS
  2015).** https://papers.neurips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems.pdf
  — a peer-reviewed reminder that ongoing maintenance cost is a real, often under-modelled
  component of total cost of ownership.
- **NIST AI 600-1, "Artificial Intelligence Risk Management Framework: Generative Artificial
  Intelligence Profile" (NIST, 2024).** https://www.nist.gov/itl/ai-risk-management-framework —
  relevant to the risk-benefit category in a business case, since unmanaged risk is a real cost.
