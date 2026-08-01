# Lecture Notes: How Language Models Work

## Introduction

Explain the main components and failure modes of language-model applications without requiring advanced mathematics.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Tokens and context

Language models process token sequences within a finite context. The context may include instructions, user content, retrieved documents, tool results and conversation history. Every one of these competes for the same limited space, and the model has no built-in sense of which parts matter most — a badly chosen retrieval chunk can crowd out the instruction that actually governs correctness. Context length has grown substantially across model generations, but a larger window is not a substitute for good selection: models attend unevenly across a long context, and content placed in the middle of a very long prompt is frequently underweighted relative to content near the start or end. Consultants sizing a design should ask "how much of what we're feeding in will actually be used" rather than "how much can we feed in."

## Instructions and structured output

Clear instructions and schemas can improve consistency, but they do not guarantee truth or safe behaviour. A schema forces the shape of an answer — a JSON object with named fields, a fixed list of categories — without forcing the content within that shape to be correct. This is a common design trap: a proposal-drafting tool that outputs a well-formed document with headings, tables and citations looks trustworthy because it is structured, but structure is a formatting property, not an evidentiary one. Instructions also do not reliably override content encountered later in the same context if that later content is phrased as an instruction itself — which is the mechanism behind prompt injection, covered below.

## Retrieval

Retrieval-augmented generation supplies selected source material at inference time, so the model can ground its answer in specific documents rather than relying only on what it learned during training. Its quality depends on source quality, chunking, ranking, permissions and conflict handling. Each of these is a separate failure surface: a document store with duplicate or superseded versions will happily retrieve the wrong one; chunking that splits a caveat from the claim it qualifies can hand the model a technically-accurate-but-misleading fragment; a ranking step tuned for keyword overlap rather than relevance can surface an off-topic but similarly worded document; and if retrieval does not respect the access permissions of the person asking, it can surface content the requester was never entitled to see. Conflict handling — what happens when two retrieved documents disagree — is frequently left undesigned, and the model will silently pick one, blend them, or invent a synthesis that neither source supports.

## Tools

Tool use lets a model request deterministic actions such as database queries, calculations or sending an email, by producing a structured call that application code then executes. This is what turns a model from a text generator into a component that can act. The application must still validate inputs, permissions and outputs at every tool boundary: the model's request to call a tool is itself a probabilistic output and can be malformed, scoped too broadly, or triggered by content the model was tricked into treating as an instruction. Treating a tool call as pre-validated simply because it came from the model is one of the more consequential mistakes in early AI application design.

## Failure modes

Typical failures include fabricated facts (confident content with no grounding), missing context (the right document existed but was not retrieved), prompt injection (content in the input persuades the model to follow attacker instructions instead of the application's), overconfident language (hedged uncertainty rendered as flat assertion), stale knowledge (the model's training data predates a relevant change), and inconsistent formatting (the same request produces differently structured output across runs). These failures are not evenly distributed: fabrication and staleness are most damaging where content is treated as ready to send with light review, while prompt injection is most damaging where the model has tool access or acts on untrusted input without a human checkpoint.

## Applying the ideas to Northstar

Northstar's proposal library, delivery repository, service catalogue and policy repository are exactly the kind of source material a retrieval-augmented design would draw on — and the data inventory already documents why that is risky. The proposal library has "mixed status and quality" with no reliable marker of which documents are approved; the service catalogue has entries that are outdated; the policy repository exists in "multiple versions." A learner applying this module's ideas should recognise that feeding these sources into retrieval without first resolving version and approval status will not produce hallucination in the usual sense — it will produce accurate retrieval of the wrong, outdated or unapproved document, surfaced with the same fluent confidence as a correct one. That is precisely the mechanism behind the pain point in current-process.md: "teams often use the most recent document they can find, not necessarily the approved one." An AI layer built on the same ungoverned sources would automate that mistake rather than fix it.

Permissions matter concretely here too. The delivery repository has "access varies by project," and the CISO is explicitly worried about "confidential client content, access control, prompt injection and audit evidence." Event inject 2 — a test user asking the prototype to reveal content from a restricted client folder — is a direct test of whether retrieval respects the same access boundaries as the underlying systems, or flattens them. A design that lets retrieval reach across project boundaries regardless of the requester's actual permissions has replicated the CISO's worst case rather than mitigated it.

Tool use is relevant wherever the design goes beyond drafting text into taking action — for example, writing a status back into the CRM or notifying a reviewer. Given the constraint that "the internal IT team can support only limited custom code," any tool integration needs to be narrow, well-validated and easy to maintain, not an open-ended action layer.

## Questions for reflection

- If Northstar's proposal library and policy repository were connected to retrieval today, unmodified, what specific wrong answers would you expect the system to produce with high confidence?
- How would you design conflict handling for a case where the proposal library and the service catalogue describe the same service differently?
- What would a prompt-injection test against Northstar's prototype look like, beyond event inject 2's restricted-folder scenario?
- Which of Northstar's data sources would you refuse to connect to retrieval until specific governance questions were answered, and what are those questions?
- Where in the design would a tool call need explicit permission checks independent of whatever the model claims about the requester's authority?

## Common misconceptions

- A longer prompt is always better.
- Retrieval eliminates hallucinations.
- Tool use makes a model autonomous and trustworthy.

## Summary

A language-model application is a system of context assembly, instructions, retrieval and tool calls, not just a model producing text — and each of those components has its own failure surface. Structure and fluency are properties of output formatting, not evidence of correctness, which is why retrieval quality, permission boundaries and conflict handling matter more to real-world reliability than prompt wording alone. Understanding these mechanisms lets a consultant predict specific, concrete failure modes for a given design rather than offering a general warning that "AI can be wrong."
