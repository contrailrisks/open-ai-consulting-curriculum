# Knowledge Area 4: Architecture and Solution Design

## Definition and purpose

Architecture and Solution Design is the knowledge area concerned with turning a defined,
scoped AI opportunity into a technical solution that behaves predictably enough to be trusted
with real work. It covers how a system is fed information, how responsibility is divided
between deterministic code, model judgement and human decision, how a narrow prototype is
built to produce real evidence rather than a demonstration, and how the lessons from that
prototype are converted into reliability and control requirements before a system is allowed
near production data or external-facing output.

A competent AI consultant needs this knowledge area because the technical decisions made here
determine whether a system fails safely or fails silently. Architecture choices made under
time pressure — indexing every available document, defaulting to an agent framework, treating
a prompt instruction as a control — tend to look reasonable in isolation and only reveal their
cost once the system is handling real, messy, sometimes confidential data in front of a real
user. This knowledge area exists to make those choices deliberate: what is authoritative and
who owns it, what a model is and is not allowed to do at each step, what a prototype is
actually testing, and what would have to go wrong for the system to cause harm before anyone
noticed.

## Scope

**In scope:**

- Designing the information environment a model draws on: sources of truth, ingestion,
  retrieval quality, permission-aware access and knowledge lifecycle
- Decomposing a business process into steps and assigning each step to deterministic code,
  supervised model judgement or a human approval gate
- Designing tool-enabled and multi-step workflows, including state, permissions, validation,
  auditability and bounded autonomy
- Evaluating when genuine multi-step agentic planning is warranted versus a fixed pipeline, and
  reasoning about modern agentic tooling choices such as the Model Context Protocol, tool
  permissioning and orchestration frameworks
- Defining a prototype's falsifiable assumptions, selecting a minimal architecture to test
  them, and validating and documenting what the prototype does and does not prove
- Identifying failure modes, designing input, output and process controls, defining fallback
  and abstention behaviour, and allocating ownership for reliability controls

**Out of scope:**

- Deciding which business problem is worth solving and whether the opportunity clears
  feasibility, desirability and viability thresholds — that scoping and prioritisation work
  belongs to the knowledge area covering discovery and opportunity assessment (KA2); KA4 begins
  once a problem and its boundaries are defined and designs the solution within them
- Proving that the built solution actually performs against its requirements, measuring
  business value, and formal evaluation methodology — that verification and value-measurement
  work belongs to the knowledge area covering evaluation and value realisation (KA5); KA4
  produces the system that KA5 tests
- Organisation-wide AI governance structures, policy-setting and risk appetite decisions that
  precede any single engagement — those foundations belong to the governance knowledge area
  (KA1) and are applied, not created, within KA4
- Commercial terms, statements of work and delivery models for how the engagement itself is
  structured and sold

## Topics

### 4.1 Context and Knowledge Engineering

**Definition**

Context and knowledge engineering is the design of the information environment a model draws
on at inference time: deciding, for every source, what is authoritative, how it is prepared
for retrieval, whether it can actually be found by a realistic query, who is allowed to see it,
and how staleness and conflict between sources are handled.

**Key concepts**

- Sources of truth: for each content type, who owns it, what marks a version as current, and
  what happens to superseded versions (archived and excluded from retrieval, not left in place)
- Ingestion and preparation failure modes: segmentation failure (a chunking approach that
  separates a rule from the exception that qualifies it) and metadata loss (ownership, approval
  status and date not preserved as structured, filterable fields)
- Recall failure versus ranking failure: recall failure is when relevant content exists in the
  index but is not surfaced for a given query (often a vocabulary mismatch between query and
  source); ranking failure is when relevant content is retrieved but ranked below lower-quality
  content — these require different fixes
- Permission-aware access: the access-control check must happen before content reaches the
  model, not as a filter applied to the model's output after the fact
- Knowledge lifecycle: refresh, deletion and conflict-handling processes, including whether a
  system can surface that two indexed sources disagree rather than silently picking one
- Structured metadata (ownership, approval status, effective date) as a precondition for
  filtering and ranking by authority, not just textual similarity

**Competency statements**

Foundation level — a practitioner should be able to:
- Define "source of truth" and explain why a repository with multiple versions of a document is
  not, by itself, a single source of truth
- Distinguish recall failure from ranking failure and state which design lever addresses each
- Explain why filtering a model's output for restricted content is a weaker control than
  filtering what reaches the model before retrieval
- Identify the categories of metadata (ownership, approval status, effective date) required to
  filter or rank content by authority rather than textual similarity alone
- Explain why citations do not, by themselves, prove that an answer is correct

Practitioner level — a practitioner should be able to:
- Given a data inventory with mixed-quality sources, classify each source's primary risk as a
  sources-of-truth problem, an ingestion problem or a permission problem, and justify what to
  fix first
- Design where in a retrieval pipeline an access-control check must sit so that it would stop a
  user from retrieving content outside their permissions, and explain why a later output review
  is not equivalent
- Evaluate a proposed retrieval design and identify specific content that would fail to surface
  due to vocabulary mismatch (recall failure) versus content that would surface but be
  outranked (ranking failure)
- Design a policy for handling content with missing or unverifiable approval status (exclude,
  include with a lower-confidence flag, or another explicit choice), and state what each choice
  costs the user
- Judge whether a proposed data source (for example, a directory built for another purpose and
  containing personal data) should be connected to a retrieval system, and identify what
  approval or review that decision requires before proceeding

**Common pitfalls**

- Treating every company document as belonging in one shared index regardless of ownership,
  status or access requirements
- Assuming vector search or semantic retrieval automatically identifies which source is
  authoritative
- Treating the presence of a citation as proof that the cited content is correct or current
- Applying access control as an output filter rather than as a pre-retrieval check
- Leaving a knowledge base static after initial ingestion with no owner responsible for
  flagging that a source has changed

### 4.2 Workflow and Agent Design

**Definition**

Workflow and agent design is the discipline of decomposing a business process into steps and
assigning each step to deterministic code, supervised model judgement or a human approval gate
based on which failure mode is tolerable at that step, then designing the state, tool access,
permissions and autonomy limits that make the resulting workflow auditable and bounded.

**Key concepts**

- Workflow decomposition: mapping each process step to a category (lookup, transformation,
  judgement call or approval gate) before deciding what role a model should play
- Code versus model, decided by tolerable failure mode: deterministic rules for requirements
  that must be exact and fail loudly and consistently; models for interpretation, extraction
  and judgement under controlled conditions where output is checked, not trusted outright
- Tool-enabled workflows require explicit state, a defined permission scope per tool, input
  validation of the model's proposed arguments before execution, and a log of what was called,
  with what arguments and what result
- Bounded autonomy set per action, not per system: a workflow can be fully autonomous at a
  low-risk step (retrieving and drafting) while being strictly gated at a high-risk step
  (sending anything external)
- Agent selection criterion: whether the task requires multi-step planning where the next
  action depends on an uncertain outcome of the previous one — most workflows described as
  "agents" are, on inspection, fixed sequences and should be built and evaluated as such
- The Model Context Protocol (MCP): an open, client-server protocol standardising how an AI
  application connects to external tools, data sources and prompts, reducing bespoke
  per-vendor integration work and the associated lock-in and rebuild cost
- Tool permissioning as a governance decision: explicit scope (read-only versus read-write),
  which records a tool can touch, and whether a human confirms before a side-effecting action
  executes
- Context window management: retrieving selectively and discarding or summarising stale
  context, since more content in context is not automatically better or cheaper
- Orchestration frameworks: valuable when they remove real boilerplate on a genuinely complex
  multi-agent system; overhead with no offsetting benefit on a workflow that is, in substance,
  a small number of fixed steps

**Competency statements**

Foundation level — a practitioner should be able to:
- Explain the difference between assigning a process step to deterministic code versus model
  judgement, framed in terms of which failure mode is tolerable rather than which is "more
  capable"
- Define bounded autonomy and explain why it should be set per action rather than per system
- Explain what the Model Context Protocol standardises and why a standards-based tool
  integration reduces vendor lock-in compared with a bespoke connector
- State the test for whether a task requires genuine multi-step agentic planning versus a fixed
  pipeline
- Identify the three elements a tool-enabled workflow needs for auditability: permission scope,
  input validation and a call log

Practitioner level — a practitioner should be able to:
- Given a described business process, decompose it into steps and classify each as lookup,
  transformation, judgement or approval gate, and defend the classification of the two or three
  hardest-to-assign steps
- Design where a hard organisational constraint (for example, "a human must approve every
  external action") is enforced — as a prompt instruction or as a control outside the model's
  control — and explain the practical risk difference between the two, including exposure to a
  vendor-side model change
- Evaluate a proposed design described as "an agent" and determine whether it performs genuine
  multi-step planning or is a fixed sequence that has been mislabelled, using evidence from the
  task's actual structure
- Specify, for a statement of work, the questions to ask a vendor about standards-based versus
  bespoke tool integration, given constraints such as limited internal capacity for custom code
- Judge whether an orchestration framework is warranted for a given workflow, distinguishing
  cases where it removes real complexity from cases where it adds a dependency without
  corresponding benefit

**Common pitfalls**

- Assuming agents are inherently more advanced or more desirable than a well-structured
  workflow
- Believing a model can safely be given open-ended responsibility for a high-stakes decision if
  the prompt is detailed enough
- Treating human review as something that can be added informally rather than as an explicit,
  enforced gate
- Conflating autonomy as a single system-wide setting instead of a per-action design decision
- Describing a proposed integration as standards-based without verifying it actually uses an
  open protocol rather than a vendor-specific implementation

### 4.3 Building a Useful Prototype

**Definition**

Building a useful prototype is the practice of testing a small number of named, falsifiable
assumptions with the smallest implementation that can produce real evidence about them, and
documenting honestly what remains missing before the system could run unsupervised in
production.

**Key concepts**

- Falsifiable assumptions stated before building starts: a testable assumption specifies what
  result would count as failure; a goal such as "show that AI can help" is a mission statement,
  not a testable assumption
- Minimal implementation tied to the assumption under test: complexity in the prototype should
  trace back to a named assumption, not to demonstrating general technical capability, and a
  polished interface is not evidence if it has never been tested against real, messy data
- Usability is not always the part to cut: if the assumption under test concerns adoption, a
  genuinely usable interface may be a higher priority than backend sophistication
- Integration visibility: data sources, credentials and external dependencies must be
  documented and reviewed even in a prototype; security and data-handling requirements do not
  relax because a system is labelled a pilot
- Validation through structured output and deterministic checks: designing prototype output so
  it can be checked against something concrete (does every claim trace to a retrieved source,
  are entities in the draft consistent with the current record) rather than relying on
  subjective prose review
- The production gap: an explicit, honest account of what is still missing in security,
  resilience, monitoring, support and governance before the prototype could operate
  unsupervised — treated as a primary deliverable, not an appendix

**Competency statements**

Foundation level — a practitioner should be able to:
- Distinguish a falsifiable prototype assumption from a general mission statement and give an
  example of each
- Explain why a polished interface tested only on curated examples does not constitute evidence
  of business value
- List the categories a prototype's production gap should address (security, resilience,
  monitoring, support, governance)
- Explain why data-handling and access requirements apply to a prototype in the same way they
  apply to a production system
- Explain why structured, checkable output narrows what a human reviewer must judge, compared
  with free-form prose output

Practitioner level — a practitioner should be able to:
- Write a prototype's core assumption as a single falsifiable sentence and state what result
  would count as disproving it
- Given time and resource constraints, decide which corners a prototype may cut and which it
  must not, and justify the distinction by reference to which risk is closest to the core of
  what could go wrong first
- Design a deterministic, checkable validation step for a specific, named risk (for example, a
  residual reference to superseded information in a draft) rather than relying on a generic
  human-review assurance
- Produce a production-gap assessment that names specific missing pieces (who owns evaluation
  after the pilot, what happens if a target metric moves in the wrong direction) rather than a
  generic statement that more testing is needed
- Evaluate whether a proposed prototype's scope decisions match its stated assumption, and
  identify where scope has drifted toward demonstrating capability rather than testing the
  assumption

**Common pitfalls**

- Treating a polished interface as proof of business value
- Leaving prototype shortcuts (skipped access control, an unmanaged credential, an untracked
  personal tool used for convenience) undocumented
- Assuming that using a larger or more capable model compensates for weak workflow or control
  design
- Writing a production-gap section as a single vague sentence instead of naming specific
  missing controls and owners
- Cutting permission-aware access or other security-relevant scope under the label "minimal,"
  when that scope was in fact central to the risk being tested

### 4.4 Reliability and Controls

**Definition**

Reliability and controls is the discipline of turning prototype lessons into system-wide design
requirements: identifying how the system can fail, designing input, output and process controls
proportionate to each failure mode, defining fallback and abstention behaviour, and assigning
an owner, detection trigger and review cycle to every control.

**Key concepts**

- Three failure classes: an output that is wrong but plausible (the most dangerous, because it
  passes casual review), an output that is visibly broken (annoying but safe, because it will
  be noticed), and a silent non-action when the system should have acted (easy to miss because
  there is no visible error)
- For each failure mode: how would this be detected, who would notice it, and what happens if
  nobody does for a week — a failure mode with no plausible detector is a design gap, not an
  acceptable residual risk
- Controls categorised by where they sit: input controls (what reaches the model — allowed
  sources, permitted document classes), output controls (what the model produces is checked
  before use — does every claim trace to a source, are referenced entities consistent with
  current records), and process controls (who can approve, what is logged, what triggers
  escalation)
- A prompt instruction is not a control: "the model should only use verified information" is an
  instruction, and a real control requires something that checks whether it was followed
- Abstention and fallback: a system that declines, asks for clarification or routes to a human
  is only a working safety mechanism if declining is cheap and low-status for the user;
  fallback paths need the same design care as the primary path
- Observability for two audiences: engineers debugging a specific failure need reproducible
  detail; auditors and risk owners need a reconstructable trail without needing the full
  original content
- Operational ownership: every control needs a named owner, trigger, response and review cycle,
  or it tends to decay silently (thresholds untuned, alerts muted, listed but non-functional)
- Reliability controls built for operational diagnosis (an audit trail explaining why an output
  was wrong) can often satisfy regulatory expectations, such as logging sufficient to
  reconstruct system behaviour and evidence of human oversight, with little extra design work
  if retention and reconstruction are considered from the start

**Competency statements**

Foundation level — a practitioner should be able to:
- Define the three failure classes (wrong-but-plausible, visibly broken, silent non-action) and
  explain why the first deserves the most control attention
- Distinguish an input control, an output control and a process control, with an example of
  each
- Explain why a prompt instruction alone does not constitute a control
- Explain why abstention only works as a safety mechanism if it is low-cost and low-status for
  the user
- Explain why a control without a named owner tends to decay over time

Practitioner level — a practitioner should be able to:
- Given a described near-miss or incident, determine which control type (input, output or
  process) would have caught it, and identify which proposed controls were designed for a
  different failure mode entirely
- Design a detection mechanism and named owner for a specific failure mode, and assess whether
  the detector is plausible (would actually surface the failure) rather than aspirational
- Distinguish a failure mode that is factually wrong from one that is accurate but
  contextually inappropriate, and design different checks for each, since a source-verification
  control will not catch a contextual-fit failure
- Evaluate a system's logging design against both an engineering-diagnosis need and an
  audit-reconstruction need, and identify gaps that would only surface when one of those
  audiences actually needed the data
- Judge whether a proposed control set has been designed to catch visibly broken outputs at the
  expense of plausible-but-wrong outputs, and redesign the allocation of control effort
  accordingly

**Common pitfalls**

- Treating a guardrail that is only a prompt instruction as equivalent to a checked control
- Assuming high average accuracy means individual failures are acceptable to leave uncontrolled
- Assuming that more logging is always safer, without considering what a control is actually
  meant to detect or who needs the resulting trail
- Concentrating control effort on visibly broken outputs while leaving confident, plausible,
  wrong outputs unchecked
- Presenting "a human reviews it" as a sufficient control without verifying the reviewer has the
  information, time and incentive to actually catch the failure

## Relationship to other knowledge areas

Architecture and Solution Design operates within the boundaries set by discovery and
opportunity assessment (KA3): the business problem, its scope and its constraints are inputs to
this knowledge area, not decisions made within it. It applies the governance foundations
established in KA1 — access control, human oversight expectations and risk tolerance are
enacted here as concrete design choices (permission-aware retrieval, bounded autonomy,
allocated control ownership) rather than restated as policy. The system this knowledge area
produces — its information architecture, its workflow, its prototype evidence and its
reliability controls — is the direct subject of the evaluation and value-realisation work in
KA5, which tests whether the built solution actually performs and pays off; KA4 is responsible
for building something that can be meaningfully tested, not for proving that it works.

## Curriculum mapping

| BoK topic | Curriculum module(s) | Key templates |
|---|---|---|
| 4.1 Context and Knowledge Engineering | [Lecture 10: Context and Knowledge Engineering](../../curriculum/10-context-knowledge-engineering/README.md) | [Knowledge and Context Design](../../templates/architecture/knowledge-and-context-design.md), [Data Source Register](../../templates/architecture/data-source-register.csv) |
| 4.2 Workflow and Agent Design | [Lecture 11: Workflow and Agent Design](../../curriculum/11-workflow-agent-design/README.md) | [AI Workflow Specification](../../templates/architecture/ai-workflow-specification.md), [RACI](../../templates/operations/raci.csv) |
| 4.3 Building a Useful Prototype | [Lecture 12: Building a Useful Prototype](../../curriculum/12-building-useful-prototype/README.md) | [Prototype README](../../templates/prototype/prototype-readme.md), [Known Limitations](../../templates/prototype/known-limitations.md) |
| 4.4 Reliability and Controls | [Lecture 13: Reliability and Controls](../../curriculum/13-reliability-controls/README.md) | [Reliability and Control Plan](../../templates/risk/reliability-and-control-plan.md), [Failure Mode Register](../../templates/risk/failure-mode-register.csv) |

## References

- **"Contextual Retrieval" — Anthropic (2024).** https://www.anthropic.com/engineering/contextual-retrieval — a concrete, benchmarked technique (contextual embeddings plus contextual BM25) for reducing retrieval failures, directly relevant to chunking and retrieval design decisions.
- **Model Context Protocol specification — Anthropic and contributors.** https://modelcontextprotocol.io/specification/2025-11-25 — the open standard for connecting models to tools, data and other agents; now governed by a multi-vendor foundation, relevant to designing where deterministic code, tool calls and model decisions sit in a workflow.
- **"Building Effective AI Agents" — Anthropic Engineering (2024).** https://www.anthropic.com/engineering/building-effective-agents — draws the workflow-versus-agent distinction this knowledge area relies on and walks through named patterns (prompt chaining, routing, orchestrator-worker, evaluator-optimizer).
- **"12-Factor Agents" — Dex Horthy / HumanLayer (GitHub).** https://github.com/humanlayer/12-factor-agents — a widely circulated, practitioner-written checklist of principles for moving an LLM prototype toward something reliable; an opinionated community resource rather than a vendor standard.
- **OWASP Top 10 for LLM Applications (2025 edition) — OWASP GenAI Security Project.** https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/ — covers risks including sensitive information disclosure, excessive agency, improper output handling and vector/embedding weaknesses, mapping closely onto this knowledge area's control categories; check for a newer edition before citing specific item numbers.
- **NIST AI 600-1, "Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile" — NIST (2024).** https://www.nist.gov/itl/ai-risk-management-framework — a government-produced catalogue of generative AI risks and mitigation actions, relevant to source authority, provenance, staleness and control-ownership design.
