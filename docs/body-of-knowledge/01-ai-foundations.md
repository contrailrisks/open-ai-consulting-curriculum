# Knowledge Area 1: AI Foundations

## Definition and purpose

AI Foundations covers the technical vocabulary, mechanisms and structural risks that a
competent AI consultant must understand before engaging with a client problem. It spans four
areas: what AI is as a family of techniques and how it differs from conventional software;
how language-model applications actually work, component by component; how those components
combine into a full application architecture, not just a model; and the risk, security and
governance concepts that bound what a responsible design can do. None of these topics concerns
a specific client engagement, business case or delivery method — they are the shared technical
grounding that every later knowledge area assumes the practitioner already has.

A consultant who lacks this grounding cannot reliably tell a client what they are actually
asking for, cannot predict how a proposed design will fail, and cannot recognise governance
gaps before they become incidents. This knowledge area exists so that suitability judgements
(Knowledge Area 2), architecture decisions (Knowledge Area 3, if applicable to the six-KA
structure), and control design (Knowledge Area 4) are built on accurate technical
understanding rather than on vendor framing or borrowed confidence. Competence here is a
precondition, not a differentiator: it is what makes the more judgement-heavy work in other
knowledge areas possible to do well.

## Scope

**In scope:**

- The technical distinction between artificial intelligence, machine learning, generative AI
  and conventional automation, including training versus inference.
- The probabilistic nature of AI output and why fluency is not evidence of correctness.
- The components of a language-model application: context and tokens, instructions and
  structured output, retrieval, tools, and their characteristic failure modes.
- The full application stack surrounding a model — interfaces, identity, orchestration, data,
  integrations, controls, monitoring and operations — and where trust boundaries and human
  decision points sit within it.
- Foundational categories of AI risk (confidentiality, integrity, availability, privacy,
  bias, safety, legal exposure, reputational harm, operational dependency) and AI-specific
  security threats such as prompt injection, insecure output handling and excessive
  permissions.
- The general shape of governance, human oversight and controls-by-design as concepts, and a
  practitioner-level orientation to the EU AI Act and GDPR sufficient to ask the right
  questions.

**Out of scope:**

- Assessing whether a specific business opportunity is AI-suitable, or comparing it against
  non-AI alternatives for a real engagement — this is opportunity assessment, covered
  elsewhere in the curriculum and in a later knowledge area.
- Business process discovery, stakeholder engagement, and scoping a statement of work — these
  are consulting-practice and engagement-management topics, not technical foundations.
- Detailed architecture decisions for a specific system (choice of vector store, orchestration
  framework, model provider) — this knowledge area explains the layers and concepts that later
  architecture work applies.
- Building and operating a specific reliability and control plan, evaluation programme, or
  incident-response process for a live system — this knowledge area establishes the categories
  of risk and the concept of controls-by-design; detailed control implementation, evaluation
  methodology and production operations belong to the knowledge areas covering reliability,
  evaluation and operations.
- Economic justification, business case construction and ROI modelling for an AI initiative.
- Change management, adoption and training design.
- Rendering legal advice on AI Act classification or GDPR compliance for a specific system —
  this knowledge area equips a practitioner to raise the right questions, not to substitute for
  qualified counsel or a client's own DPO.

## Topics

### 1.1 What AI Is and Is Not

**Definition**

AI is a family of techniques — not a single technology or a fixed level of autonomy — used for
tasks associated with perception, prediction, generation, classification or decision support.
A practitioner must be able to separate predictive systems (which estimate labels, values or
probabilities and can often be checked against a ground truth) from generative systems (which
produce new, open-ended content that is harder to score automatically and easy to mistake for
a finished, checked artefact). Many useful applications combine both with conventional,
deterministic software.

**Key concepts**

- The difference between training (adjusting model parameters using data, typically before
  deployment, at significant compute cost) and inference (applying an already-trained model to
  new input, at much lower marginal cost), and why this distinction affects what can and
  cannot be "fixed" after deployment.
- Predictive versus generative systems, and why they have different failure modes, review
  needs and cost profiles.
- Probabilistic behaviour: AI systems produce likely outputs, not guaranteed answers, and
  fluent output can be typographically indistinguishable from carefully verified output.
- The criteria for deciding when a rule-based, deterministic or conventional-software
  alternative would meet a need more cheaply, safely or reliably than an AI system.
- Why "the model learned something wrong" is frequently a misdiagnosis of an inference-time
  problem (bad retrieval, a bad prompt, a missing tool result) rather than a training-data
  problem.

**Competency statements**

Foundation level — a practitioner should be able to:
- Define artificial intelligence, machine learning and generative AI, and give an example of
  each that a non-technical stakeholder would recognise.
- Explain, in plain terms, the difference between training and inference and state one
  practical consequence of that difference (for example, that training data cannot easily be
  "untrained").
- Distinguish a predictive task from a generative task given a short description of a business
  request.
- Identify, in a piece of AI-generated output, that fluency alone does not indicate the output
  is grounded in evidence.

Practitioner level — a practitioner should be able to:
- Given an ambiguous client request such as "we want an AI assistant," decompose it into its
  constituent technical problems (for example, retrieval/findability versus generative
  drafting) and explain why they require different designs and carry different risk profiles.
- Evaluate whether a proposed AI solution could be replaced by a deterministic rule, database
  query or workflow redesign, and articulate specifically what the non-AI alternative would
  fail to do.
- Judge, from a description of an underlying data source, whether a generative system built on
  it is likely to produce well-formed but ungrounded output, and explain the reasoning.
- Recommend where in a workflow probabilistic, plausible-but-wrong output would cause the most
  damage, and identify who is positioned to catch it.

**Common pitfalls**

- Treating AI as one product category rather than a family of techniques with different
  properties.
- Assuming generative AI understands facts because it writes fluently.
- Assuming every repetitive process should use AI, without testing whether a simpler,
  deterministic alternative would work.

### 1.2 How Language Models Work

**Definition**

A language-model application is a system of context assembly, instructions, retrieval and tool
calls — not simply a model producing text. Each of these components has its own failure
surface, and understanding them lets a practitioner predict specific, concrete failure modes
for a given design rather than offering a general warning that "AI can be wrong."

**Key concepts**

- Tokens and context: models process token sequences within a finite context window that
  competes for space among instructions, user content, retrieved documents, tool results and
  conversation history; a larger context window is not a substitute for good selection, since
  models attend unevenly across long context.
- Instructions and structured output: schemas and clear instructions can improve consistency
  of form, but do not guarantee the truth or safety of the content within that form.
- Retrieval-augmented generation: supplies selected source material at inference time so a
  model can ground its answer in specific documents; its quality depends on source quality,
  chunking, ranking, permissions and conflict handling, each a distinct failure surface.
- Tool use: lets a model request deterministic actions via a structured call that application
  code then executes; the model's request to call a tool is itself a probabilistic output and
  must be validated at every tool boundary, not trusted because it came from the model.
- Characteristic failure modes: fabricated facts, missing context, prompt injection,
  overconfident language, stale knowledge and inconsistent formatting, and which of these each
  design choice makes more or less likely.

**Competency statements**

Foundation level — a practitioner should be able to:
- Explain, at a practical level, what a token and a context window are and why competing
  content within that window matters.
- Distinguish instructions, retrieved context, tool results and conversation memory as
  separate inputs to a model.
- List the common causes of unsupported or inconsistent model output (fabrication, missing
  context, prompt injection, stale knowledge, formatting inconsistency).
- Explain why a structured (schema-conforming) output is not the same as a correct output.

Practitioner level — a practitioner should be able to:
- Given a described data source (for example, a document repository with mixed approval
  status), evaluate what specific wrong answers a retrieval-augmented design built on it,
  unmodified, would produce with high confidence.
- Design conflict handling for a scenario where two retrieved sources disagree, and justify
  the chosen resolution rule.
- Assess whether a proposed tool-calling design validates permissions and inputs independently
  of the model's own justification for making the call, and identify the gap if it does not.
- Compare a prompt-only, a retrieval-supported and a tool-enabled design for the same task, and
  recommend which is appropriate given the task's evidentiary and action requirements.

**Common pitfalls**

- Assuming a longer prompt or larger context window is always better.
- Assuming retrieval eliminates hallucination, rather than changing its failure mode (accurate
  retrieval of the wrong, outdated or unapproved document).
- Assuming tool use makes a model autonomous and trustworthy, rather than treating each tool
  call as requiring independent validation.

### 1.3 The AI Application Stack

**Definition**

A production AI application is a stack of interdependent layers — interface, identity,
orchestration, model, data, integrations, controls, monitoring and operations — and its safety
and reliability are determined mostly by the layers around the model, not by the model itself.
A practitioner must be able to move from model-centric thinking to full application
architecture, tracing data flows and trust boundaries rather than treating "which model" as the
main design decision.

**Key concepts**

- The distinct application layers and the decisions made independently within each: interface
  (what a user can ask for), identity (who they are and what they can see), orchestration
  (which prompts, retrieval calls and tools run and in what order), controls (what is blocked,
  logged or escalated), and monitoring (whether anyone finds out when something goes wrong).
- Data-flow mapping: tracing what enters the system, what is transformed, where it is stored,
  what is logged, what is sent to third-party providers, what is cached, and what is retained,
  for every category of data.
- Trust boundaries: points where data crosses organisations, cloud services, regions, user
  roles or security zones, each potentially governed by different legal, contractual and
  security guarantees.
- Human decision points as a designed control with explicit timing, authority and evidence —
  not an informal promise — including what the reviewer sees, how much time they have, whether
  they can actually block release, and whether review is recorded.
- Operational dependencies: availability, latency, silent model updates, quotas and vendor
  outages, and the need for a fallback path when a hosted model behaves differently or becomes
  unavailable.

**Competency statements**

Foundation level — a practitioner should be able to:
- Name the major layers of an AI-enabled application (interface, identity, orchestration,
  model, data, integrations, controls, monitoring, operations).
- Explain why "we picked a good model" is not equivalent to "we designed a good application."
- Identify a trust boundary in a described data flow (for example, a call to a third-party
  model API).
- Explain what distinguishes a real human-oversight control from an informal promise.

Practitioner level — a practitioner should be able to:
- Given a described business workflow and its underlying data sources, map processing,
  storage, trust boundaries and data flows, and identify which layer — not the model — carries
  the greatest risk.
- Evaluate a "human must approve" control design against specific criteria (authority, time,
  visibility of sources, power to block) and judge whether it is a real control or a formality.
- Assess a design's resilience to an operational disruption (a model provider changing output
  behaviour, a regional outage) and recommend a fallback approach.
- Recommend, for a given organisation's technical capacity, which layers of the stack should be
  bought versus built, and explain the resulting vendor-dependency trade-off.

**Common pitfalls**

- Treating the model as the whole application.
- Treating a prototype architecture diagram as sufficient for production use.
- Assuming cloud services remove the need for ownership of data flows, permissions and
  operational continuity.

### 1.4 AI Risk, Security and Governance Fundamentals

**Definition**

AI risk is not a single item to "address" but a set of distinct categories — confidentiality,
integrity, availability, privacy, bias, safety, legal exposure, reputational harm and
operational dependency — each requiring its own owner, control and test. Security threats
specific to AI systems arise largely from a model's inability to reliably distinguish trusted
instructions from untrusted input encountered in retrieved documents, tool results or
conversation history. Governance and human oversight function as real controls only when they
specify a named authority, adequate time and the power to block release.

**Key concepts**

- Risk categories and their overlap: for example, a confidentiality failure is often also a
  privacy failure (if the exposed document contains personal data) and a legal-exposure
  failure (if it breaches a confidentiality clause) — each category needs its own owner.
- AI-specific security threats: prompt injection, insecure output handling, excessive
  permissions, data leakage, unsafe tool calls and supply-chain compromise, and why prompt
  injection is treated as a distinct threat class rather than a variant of an existing one.
- Governance as a concrete allocation of authority: named roles for approving, operating,
  changing, monitoring and stopping a system, plus a defined escalation path.
- Controls by design: controls embedded in architecture and workflow (enforced access
  permissions, an approval gate built into the system) survive deadline pressure in a way that
  documented-but-unenforced policy does not.
- The general shape of the EU AI Act's risk-tier system (unacceptable, high, limited, minimal
  risk) and the core GDPR concepts relevant to an AI system built on organisational data
  (lawful basis, data minimisation, cross-border transfer, Data Protection Impact
  Assessments) — understood as a basis for asking the right questions, not for rendering legal
  conclusions.

**Competency statements**

Foundation level — a practitioner should be able to:
- List the major AI risk categories and give an example of how two categories can overlap in
  a single incident.
- Define prompt injection and explain why it differs from a traditional software input-
  validation threat.
- State the four questions a real human-oversight design must answer (what the reviewer sees,
  how much time they have, whether they can block release, what triggers escalation).
- Describe, at a high level, the EU AI Act's risk-tier structure and the GDPR concepts of
  lawful basis and data minimisation.

Practitioner level — a practitioner should be able to:
- Given a described AI system and its data sources, identify which risk categories apply, name
  a plausible owner for each, and specify what evidence would show the risk is controlled
  rather than merely documented.
- Evaluate whether a proposed access control operates at the data or orchestration layer, or
  only as an instruction to the model, and judge whether it would withstand a deliberate probe.
- Assess a "human must approve" design against a scenario where reviewers resist reviewing
  (for example, because they believe the system should own accuracy), and judge whether the
  control would survive intact or collapse into rubber-stamping.
- Identify the specific questions that would need to be answered — and by whom — to determine
  whether a given AI use case is likely to be classified as high-risk under the EU AI Act or
  requires a Data Protection Impact Assessment under GDPR, without asserting a compliance
  conclusion.

**Common pitfalls**

- Believing governance blocks innovation, rather than treating it as a precondition for
  sustainable innovation.
- Believing a disclaimer transfers accountability to users.
- Believing human-in-the-loop is meaningful without defined authority, adequate time and the
  power to block release.

## Relationship to other knowledge areas

KA1 supplies the shared technical vocabulary and risk categories that every other knowledge
area depends on. Judging whether a specific business opportunity is AI-suitable requires the
predictive/generative distinction and the "when not to use AI" test established in Topic 1.1.
Architecture and delivery decisions build directly on the application-stack layers and trust-
boundary analysis in Topic 1.3, applying them to a specific engagement's data sources and
constraints. The risk categories, security threats and governance concepts in Topic 1.4 are the
foundation on which detailed reliability and control design, evaluation programmes and
production operations are built in later knowledge areas — those areas specify how a control is
implemented and tested, while KA1 establishes what the control categories are and why they
matter. Without this foundational layer, later judgement-heavy work in discovery, engagement,
architecture, evaluation, economics and delivery has no stable technical ground to stand on.

## Curriculum mapping

| BoK topic | Curriculum module(s) | Key templates |
|---|---|---|
| 1.1 What AI Is and Is Not | [Lecture 1: What AI Is and Is Not](../../curriculum/01-what-ai-is/README.md) | [AI System Classification](../../templates/classification/ai-system-classification.md) |
| 1.2 How Language Models Work | [Lecture 2: How Language Models Work](../../curriculum/02-how-language-models-work/README.md) | [LLM Interaction Patterns](../../templates/architecture/llm-interaction-patterns.md) |
| 1.3 The AI Application Stack | [Lecture 3: The AI Application Stack](../../curriculum/03-ai-application-stack/README.md) | [Data Flow Notes](../../templates/architecture/data-flow-notes.md), [Architecture Decision Record](../../templates/architecture/architecture-decision-record.md) |
| 1.4 AI Risk, Security and Governance Fundamentals | [Lecture 4: AI Risk, Security and Governance](../../curriculum/04-risk-security-governance/README.md) | [AI Risk Register](../../templates/risk/ai-risk-register.csv), [Permitted Use Statement](../../templates/governance/permitted-use-statement.md), [Threat Model](../../templates/risk/threat-model.md), [Human Oversight Design](../../templates/governance/human-oversight-design.md) |

## References

- **The 2026 AI Index Report** — Stanford HAI (Stanford Institute for Human-Centered AI).
  (<https://hai.stanford.edu/ai-index/2026-ai-index-report>)
- **OECD.AI Policy Observatory — definition of an AI system** — OECD.
  (<https://oecd.ai/en/ai-principles>)
- **"Attention Is All You Need"** — Vaswani et al., Google (2017).
  (<https://arxiv.org/abs/1706.03762>)
- **"Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"** — Lewis et al. (2020).
  (<https://arxiv.org/abs/2005.11401>)
- **AI Risk Management Framework (AI RMF 1.0)** — NIST.
  (<https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf>)
- **OWASP Top 10 for LLM Applications (2025)**.
  (<https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/>)
- **Regulation (EU) 2024/1689 (EU AI Act)** — official text, EUR-Lex.
  (<https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng>)
