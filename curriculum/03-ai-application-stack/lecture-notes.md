# Lecture Notes: The AI Application Stack

## Introduction

Move from model-centric thinking to complete application architecture.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Application layers

A production AI application includes interfaces, identity, orchestration, models, data, integrations, controls, monitoring and operations. Each layer is a place decisions get made and can go wrong independently of the model: the interface layer decides what a user can even ask for; identity decides who they are and what they are entitled to see; orchestration decides which prompts, retrieval calls and tools run in what order; controls decide what gets blocked, logged or escalated; monitoring decides whether anyone finds out when something goes wrong. A common early-career mistake is treating "we picked a good model" as equivalent to "we designed a good application" — the model is one layer among many, and often not the one that determines whether the system is safe or reliable in production.

## Data flows

Consultants should trace what data enters the system, where it is transformed, where it is stored and who can access it — for every category of data, not just the obvious ones. This means following a request end to end: what the user submits, what gets retrieved to answer it, what gets logged for audit, what gets sent to a third-party model provider, what gets cached, and what gets retained after the session ends. Mapping this flow usually surfaces at least one place where sensitive data travels further than anyone intended — a document retrieved for context that also gets included in a logged prompt, for instance, or a chat transcript retained indefinitely for "quality improvement" with no retention policy attached.

## Trust boundaries

Trust changes when data crosses organisations, cloud services, regions, user roles or security zones. Each crossing is a point where a consultant should ask "under what contract, and with what technical control, does this data move here." A single application can cross several boundaries in one request: from the user's device, to the company's identity provider, to an orchestration service, to a third-party model API, to a vector database, and back. Treating this as one trusted zone because it is "our application" hides the fact that each hop may have different legal, contractual and security guarantees attached to it.

## Human decision points

Human approval is a designed control, not an informal promise. Its timing, authority and evidence should be explicit: at what point in the workflow does review happen, does the reviewer have the authority (and the time) to actually reject the output, and is there a record that review took place and what was checked. A "human in the loop" that consists of a tired reviewer skimming a well-formatted document under time pressure is not the same control as a reviewer given a checklist, source citations and enough time to verify claims against them. Consultants should design the review step with the same rigour as the generation step, because a weak review point undermines every other control in the system.

## Operational dependencies

Availability, latency, model changes, quotas and vendor outages can affect the business process once an AI component is embedded in it. Unlike a static piece of internal software, a hosted model is a service the organisation does not fully control: providers update models (sometimes silently), change pricing and rate limits, and occasionally have outages. A design that has no fallback path when the model is unavailable or behaves differently after an update has made the business process dependent on a vendor's operational choices, not just its own.

## Applying the ideas to Northstar

The Northstar case is, structurally, an application-stack case even though it is framed as a request for "a chatbot." Applying this module means resisting the pull to jump straight to the model and instead mapping the layers the request actually touches.

Start with data flow and trust boundaries. Northstar's data inventory lists sources with meaningfully different sensitivity: the delivery repository is "client confidential" with access that "varies by project," the CRM holds personal and commercial data, and the staff directory holds personal data never designed for proposal search. If a proposal-drafting application retrieves across these sources to assemble a draft, the orchestration and identity layers — not the model — determine whether a junior consultant on one account can see another account's confidential delivery content. This is the exact concern raised by both the CISO (access control, prompt injection, audit evidence) and the DPO (data sources, personal data, cross-border processing, retention). A design review that only asks "is the model good" will miss this entirely.

Human decision points map directly onto the constraint that "a human must approve every external proposal." This module's distinction between a real control and an informal promise matters here: does the approver in Northstar's design see the sources behind each claim, or just the finished prose? Event inject 4 — senior consultants refusing to review drafts because they believe the system should be responsible for accuracy — is what happens when the human decision point is designed as a formality rather than a real control with defined authority and adequate time.

Operational dependencies connect to two explicit case elements: the constraint that Northstar "prefers services hosted in approved regions" (a trust-boundary and vendor-dependency issue at once), and event injects 3 and 8, where the model provider changes output behaviour and regional availability respectively. A design with no monitoring for output drift and no fallback for regional unavailability will experience these injects as production incidents rather than anticipated risks.

## Questions for reflection

- Walking Northstar's proposal-drafting request through interface, identity, orchestration, model, data, integration, controls and monitoring layers — which layer currently has the weakest design, and why?
- Where does data cross a trust boundary in a plausible Northstar design, and what governs that crossing today?
- Is the "human must approve" control in a Northstar design a real control (defined authority, adequate time, visible sources) or an informal promise? What evidence would tell you which?
- How would your Northstar design behave if the model provider changed output behaviour overnight, as in event inject 3?
- Given that "the internal IT team can support only limited custom code," which layers of the stack should Northstar buy versus build, and what does that choice do to its dependency on vendors?

## Common misconceptions

- The model is the whole application.
- A prototype diagram is sufficient for production.
- Cloud services remove the need for ownership.

## Summary

An AI application is a stack of interdependent layers — interface, identity, orchestration, model, data, integrations, controls, monitoring and operations — and its safety and reliability are determined mostly by the layers around the model, not the model itself. Data-flow mapping and trust-boundary analysis reveal where sensitive information travels and under what guarantees, while human decision points and operational dependencies determine whether the system remains controllable once it leaves the design phase. A consultant who can describe a client's request in terms of this full stack, rather than as "which model should we use," is positioned to catch the risks that model selection alone will never surface.
