# Lecture Notes: What AI Is and Is Not

## Introduction

Build a common language for discussing AI and distinguish AI from conventional software and automation.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## A practical definition

AI is a family of techniques that performs tasks associated with perception, prediction, generation, classification or decision support. The term does not describe one technology or one level of autonomy. A spam filter, a fraud-scoring model, a demand forecast and a chatbot are all "AI" in common usage, but they differ enormously in how they fail, what they cost to run and how much a human needs to check their output. When a client says "we want to use AI," the first job is to find out which of these very different things they actually mean — and, more often than not, that they have not yet decided.

## Predictive and generative systems

Predictive systems estimate labels, values or probabilities: will this opportunity close, is this email spam, what is the expected margin on this engagement. Their output is usually narrow and can often be checked against a ground truth once it arrives. Generative systems produce new text, images, audio, code or other content. Their output is open-ended, harder to score automatically, and easier to mistake for a finished, checked artefact simply because it reads well.

Many useful applications combine both with conventional software: a predictive step that ranks or filters, a generative step that drafts, and deterministic code that formats, stores and routes the result. Consultants should resist framing an engagement as "we are building a chatbot" when the underlying need might be better served by a classifier, a search improvement, or no model at all.

## Training and inference

Training adjusts model parameters using data, typically before deployment and at significant compute cost. Inference applies the already-trained model to new inputs, one request at a time, at much lower marginal cost. Consultants need to keep the distinction sharp for three practical reasons. First, data used in training becomes durably embedded in the model's behaviour in ways that are hard to remove — this matters when a client asks "can we untrain it on that document." Second, the cost, latency and failure profile of an application depend almost entirely on inference-time choices (model size, context length, number of calls), not on training. Third, "the model learned something wrong" is often actually an inference-time problem — bad retrieval, a bad prompt, a missing tool result — that has nothing to do with training data at all, and misdiagnosing it wastes an engagement's early weeks.

## Probabilistic behaviour

Many AI systems produce likely outputs rather than guaranteed answers. A generative model predicts a plausible next token given everything before it; it does not consult a source of truth unless one has been deliberately wired in. Fluency can hide uncertainty, missing evidence or incorrect reasoning — a confidently written paragraph and a carefully verified one can be typographically indistinguishable. This is the central reason review processes, citations and provenance matter more for generative AI than for most conventional software: the failure mode is not a crash or an error code, it is a plausible-looking wrong answer that a busy reviewer approves.

A useful worked example: asked to summarise a project's outcomes, a language model with no access to the actual project documents will still produce a fluent, structured, specific-sounding summary. Nothing in its output signals that it invented the numbers. The only defence is knowing, before you ask, what evidence the model actually had.

## When not to use AI

Conventional rules, database queries, workflow automation or process redesign are often cheaper, safer and easier to maintain. A rule ("route requests over €50,000 to a senior reviewer") is auditable, testable and free to run. A model that approximates the same rule adds cost, latency, and a new failure mode, for no behavioural benefit. AI earns its cost when the task genuinely requires handling variation, ambiguity or unstructured input that rules cannot practically enumerate — for example, drafting prose that must adapt to an unpredictable brief, or finding relevant precedent across inconsistently organised documents. Before proposing AI, a consultant should be able to state, specifically, what a non-AI alternative would fail to do.

## Applying the ideas to Northstar

Northstar's leadership asked for "an AI assistant" without first establishing whether the underlying task is predictive, generative, retrieval-based, or simply a matter of fixing broken workflow. Applying this module's ideas means pulling that request apart before agreeing to build anything.

Start by separating what the case actually evidences from what is merely proposed. The case pack shows a proposal process where search alone takes thirty minutes to several hours (current-process.md), where content reuse is informal, and where the Head of Sales wants a system that "can draft proposals from customer requests." A learner applying this lecture's distinction should notice that at least two different problems are being conflated: a retrieval/findability problem (locating the right, approved prior content) and a generative-drafting problem (producing new proposal text). These call for different designs, different data readiness, and different risk profiles — retrieval failures return nothing or the wrong document; generative failures can insert a plausible but wrong or outdated claim, which is exactly the failure the Head of Delivery is worried about ("reused content may be inaccurate or inappropriate for a new client").

Next, apply the "when not to use AI" test to the process itself. Some of Northstar's reported pain points — inconsistent templates across business units, no recorded approval status on 35 percent of proposals (event inject 1), an opportunity system that "does not store enough information to automate the whole process" — are data-hygiene and workflow-design problems, not model problems. A consultant who proposes a generative drafting tool on top of an unmanaged proposal library is building fluent generation on an unreliable evidence base, which will produce exactly the probabilistic-behaviour failure this lecture describes: confident, well-formatted proposals containing stale or wrong content, including the near-miss in event inject 7 where an old client name almost went out in a live proposal.

Finally, connect the distinction between training and inference to Northstar's constraint that "no business unit has agreed to own model evaluation after the pilot." Whatever is deployed will keep running at inference time indefinitely, with no training step to "fix" bad behaviour after launch. Ownership of ongoing evaluation is not a nice-to-have; it is the only mechanism available to catch drift once the pilot ends.

## Questions for reflection

- Is the capability Northstar actually needs predictive, generative, retrieval-based, or some mix — and does the current request name the right one?
- Where in the proposal process would a plausible-sounding but wrong output do the most damage, and who would be positioned to catch it?
- Which of Northstar's reported pain points would be solved by better data governance or workflow design alone, with no model involved?
- What would you need to see in the data inventory to trust that a generative system's outputs are grounded in approved, current content rather than fluent invention?
- If a pilot succeeds on the metrics leadership cares about, what evidence would you still want before recommending a wider rollout?

## Common misconceptions

- AI is one product category.
- Generative AI understands facts because it writes fluently.
- Every repetitive process should use AI.

## Summary

AI is not a single technology or a fixed level of autonomy; it spans predictive systems, generative systems and combinations of both with conventional software, each with different costs, failure modes and review needs. Because generative output is fluent regardless of whether it is grounded in evidence, probabilistic behaviour is the risk that most distinguishes AI projects from ordinary software projects. The practical discipline this lecture teaches is to name precisely which kind of system a request actually requires, and to check whether a simpler, deterministic alternative would meet the same need before reaching for a model at all.
