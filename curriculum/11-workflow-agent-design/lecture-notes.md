# Lecture Notes: Workflow and Agent Design

## Introduction

Design end-to-end workflows with bounded model responsibilities.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Workflow decomposition

Start with the business process and identify steps, decisions, data and outcomes. Northstar's
own ten-step proposal process is a ready-made example: receiving a request, creating an
opportunity record, assigning a lead, searching prior content, gathering input, drafting,
senior review, legal or security review, approval and sending. Decomposition means mapping each
step to a category — is this step a lookup, a transformation, a judgement call, or an approval
gate — before deciding what, if anything, a model should do at that step. Skipping
decomposition and instead asking "where can we put AI in this process" produces designs that
optimise for AI usage rather than for the outcome.

## Code versus model

Deterministic rules should handle requirements that must be exact. Models are useful for
interpretation, extraction and judgement under controlled conditions. The dividing line is not
about which is more capable in the abstract — it is about which failure mode you can tolerate.
A step that must always produce the same answer given the same input (checking whether a client
name appears on an exclusion list, calculating a discount from a fixed formula) belongs in code,
because code fails loudly and consistently when it fails, while a model can fail differently
each time on the same input. A step that requires judging whether a paragraph of prior delivery
content is relevant to a new, differently worded request is a genuine interpretation task, and
this is where a model earns its place — provided its output is checked, not trusted outright.

A useful worked distinction: extracting a client's stated budget range from a free-text request
is well suited to a model, because the input is unstructured language. Calculating whether that
budget clears the company's minimum margin threshold is not — that comparison should be a fixed
rule applied to the model's extracted output, not something asked of the model directly, because
a wrong threshold comparison is a silent, hard-to-detect error while a wrong extraction is
usually visible on inspection.

## State and tools

Tool-enabled workflows need explicit state, permissions, validation and auditability. Giving a
model the ability to call a tool — search a repository, update a record, send a message — is a
different design decision from giving it the ability to answer a question, because a tool call
has a side effect that may not be reversible. Each tool a model can call should have a defined
permission scope (what can it actually touch), input validation (is the model's proposed
argument checked before execution, not just accepted), and a log of what was called, with what
arguments, and what the result was. Without this, "the system did something wrong" becomes an
unanswerable question rather than a debuggable one.

## Bounded autonomy

The system should have clear action limits, approval points and stop conditions. Autonomy is
not a single dial from "fully manual" to "fully autonomous" — it should be set per action, not
per system. A drafting workflow might reasonably be fully autonomous at the step of retrieving
candidate content and drafting a first pass, while being strictly gated — no autonomous action
at all — at the step of sending anything external. Conflating these into one autonomy setting for
the whole workflow is a common design error: it either over-restricts the low-risk steps or
under-restricts the high-risk ones.

## Agent selection

Multi-agent patterns should solve a real coordination problem rather than serve as a design
fashion. The relevant question is not "should this be an agent" but "does this task require
multi-step planning where the next action depends on the outcome of the previous one, in a way a
single well-structured prompt and a fixed pipeline cannot handle." A large share of workflows
that get described as "agents" are, on inspection, a fixed sequence of steps with no real
branching — which is a workflow, and should be built and evaluated as one, because a fixed
pipeline is far easier to test, monitor and explain to a client than an agent loop that decides
its own next step. Reach for genuine agentic, multi-step planning only when the task's structure
actually requires it — for example, an assistant that must decide, based on what it finds, which
of several different follow-up searches to run next.

## Modern agentic tooling: MCP and practical design patterns

By 2026, one standard is worth understanding well enough to discuss with a vendor: the Model
Context Protocol (MCP), an open protocol originally published by Anthropic in late 2024 and
since adopted more broadly across the industry. MCP standardises how an AI application connects
to external tools, data sources and systems, using a client-server architecture: an MCP server
exposes a defined set of tools, data resources and prompts in a common format, and any MCP-
compatible client (an AI application or agent runtime) can connect to it without custom
integration code for that specific server. The problem it solves is straightforward — before a
common protocol, connecting a model-based application to, say, a CRM, a document repository and
a messaging system meant writing three bespoke integrations, one per system, often redone for
each model provider. MCP separates "how do I expose this system to an AI application" from
"which model or vendor is consuming it," similar in spirit to how a common driver interface lets
many devices work with many operating systems without a custom driver for every pairing.

For a consultant, MCP matters less as a technical detail and more as a set of questions to ask a
vendor or to specify in a statement of work: does the proposed tool integration use a standard
protocol, or is it a bespoke connector that only this vendor can maintain and only works with
this specific model? If the model provider changes — plausible over a multi-year engagement — how
much of the tool integration layer would need to be rebuilt? A standards-based integration
reduces vendor lock-in and rebuild cost; a bespoke one may be faster to build initially but
creates a maintenance dependency worth pricing into the commercial terms covered in an earlier
module.

Beyond the protocol layer, several practical patterns are worth being able to reason about
without necessarily implementing them yourself:

- **Tool permissioning.** Every tool exposed to a model should have an explicit scope — read-only
  versus read-write, which records it can touch, whether a human confirms before a side-effecting
  action executes. This is a governance decision, not just an engineering one, and it is the kind
  of clause that belongs in a statement of work, not left to the implementation team's discretion.
- **Context window management.** A model's context window is finite, and stuffing it with
  everything that might be relevant degrades both cost and quality — more content is not free and
  is not automatically better. Practical designs retrieve selectively, summarise or discard stale
  context, and are explicit about what is kept across a multi-step interaction versus discarded
  after each step.
- **Multi-step planning versus single-shot.** A single well-structured prompt with retrieved
  context is cheaper, faster and easier to evaluate than a multi-step agent loop, and should be
  the default. Multi-step planning earns its added cost and reduced predictability only when the
  task genuinely requires deciding the next action based on an uncertain outcome of the previous
  one.
- **Orchestration frameworks: value versus overhead.** A framework that manages tool-calling,
  state and retries can remove real boilerplate on a complex multi-agent system. On a workflow
  that is, in substance, five fixed steps, the same framework adds a layer of abstraction, a
  dependency, and debugging difficulty for no corresponding benefit. The question to ask before
  adopting one is the same question that opens this module: does the task's actual structure
  require what the framework provides, or would a simpler, directly-coded pipeline do the same
  job with less to maintain.

Consultants do not need to implement MCP servers themselves to use this material well. The
practical skill is being able to ask a vendor precise questions about these choices, and to
recognise when a proposed design reaches for agentic complexity the underlying task does not
require.

## Applying the ideas to Northstar

Mapped against Northstar's ten-step process, several steps are lookups or transformations well
suited to model assistance under supervision (searching prior content, drafting a first pass from
retrieved material), while others are judgement or approval gates that should remain
deterministic checkpoints regardless of how capable the model becomes — senior review, legal or
security review, and final approval and sending. The constraint that "a human must approve every
external proposal" is, in this module's terms, a bounded-autonomy requirement stated explicitly
in the case, and it should map directly to a hard stop condition in the workflow design, not a
recommendation the model can override.

The scope-creep event, where the sponsor requests automated pricing recommendations, is a direct
test of the code-versus-model distinction: pricing involves fixed business rules (margin
thresholds, approved discount bands) mixed with judgement (is this client relationship worth a
discretionary discount). A design that hands the whole pricing decision to a model conflates a
step that should be deterministic with one that requires judgement, and is likely to fail exactly
where fixed rules exist to prevent inconsistent outcomes.

The model-change event inject — the provider announcing a model update with different output
behaviour — is a concrete argument for the MCP and tool-permissioning material above: a workflow
whose tool integrations are standards-based and whose autonomy limits are enforced outside the
model (not just requested of it in a prompt) is far less exposed to a vendor-side model change
than one where behaviour limits exist only as prompt instructions the new model version might
interpret differently. Given the IT team's limited capacity for custom code, a workflow built as
a small number of clearly bounded steps, using standard integration patterns where possible, is
also more maintainable than a bespoke multi-agent system that only the original consultant fully
understands.

## Questions for reflection

- Map three steps of Northstar's proposal process to "lookup," "transformation," "judgement" or
  "approval gate." Which category did you find hardest to assign, and why?
- Where exactly would you enforce the "a human must approve every external proposal" constraint
  in your workflow design — as a prompt instruction, or as a hard stop outside the model's
  control? What's the practical difference?
- Is Northstar's proposal-drafting assistant genuinely an agentic, multi-step planning problem, or
  a fixed pipeline that has been described as an agent for other reasons? What evidence from the
  case would settle that?
- If you were specifying tool integrations for this engagement in a statement of work, what would
  you ask the vendor about standards-based versus bespoke connectors, given the case's warning
  that the IT team can support only limited custom code?
- How would a workflow built with explicit tool permissioning and externally enforced autonomy
  limits have changed the outcome of the model-change event, compared with one that relied on
  prompt instructions alone?

## Common misconceptions

- Agents are always more advanced than workflows.
- A model can safely decide anything if a prompt is detailed.
- Human review can be added informally.

## Summary

Workflow and agent design starts from the business process, not from the model, and assigns each
step to code, to supervised model judgement, or to a human approval gate based on which failure
mode is tolerable at that step. Multi-agent, multi-step planning patterns are justified only when
a task genuinely requires deciding its next action based on an uncertain prior result — most
workflows do not, and are better built and evaluated as fixed pipelines. Standards such as the
Model Context Protocol reduce the cost of bespoke tool integration and vendor lock-in, but the
consultant's core job remains unchanged: enforce autonomy limits outside the model wherever the
consequence of being wrong is serious, and be able to justify, step by step, why each part of the
design is deterministic, model-assisted, or human-gated.
