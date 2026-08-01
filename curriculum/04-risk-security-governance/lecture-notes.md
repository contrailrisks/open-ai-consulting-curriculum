# Lecture Notes: AI Risk, Security and Governance

## Introduction

Establish responsible boundaries before solution design begins.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Risk categories

AI risk includes confidentiality, integrity, availability, privacy, bias, safety, legal exposure, reputational harm and operational dependency. These categories overlap in practice: a confidentiality failure (a document surfaced to the wrong person) is often also a privacy failure (if that document contains personal data) and a legal-exposure failure (if it breaches a contractual confidentiality clause). Treating risk as a single checklist item — "have we thought about AI risk" — misses that each category needs a different owner, a different control and a different test. A consultant's job in scoping is to name which categories actually apply to a given design, rather than asserting that all risk has been "addressed."

## Security threats

Threats include prompt injection (input content that manipulates the model into ignoring its instructions), insecure output handling (treating model output as safe to render, execute or store without validation), excessive permissions (the system able to reach more data or take more action than the task requires), data leakage (sensitive content surfacing in logs, retrieved context or model responses to the wrong audience), unsafe tool calls (the model triggering an action without adequate validation) and supply-chain compromise (a compromised dependency, plugin or data source affecting the system). These threats are distinct from traditional software security threats mainly in where the untrusted input can enter: in a conventional application, untrusted input arrives through defined fields; in an AI application, untrusted input can arrive through retrieved documents, tool results or conversation history, any of which the model may treat as an instruction if it is phrased like one. This is why prompt injection is often described as a new class of threat rather than a variant of an old one — the attack surface is the model's inability to reliably distinguish data from instruction.

## Governance

Governance defines who may approve, operate, change, monitor and stop an AI system. This needs to be concrete enough to survive a real incident: not "the business owns it" but a named role with the authority to pause the system, a named role who signs off on model or prompt changes, and a defined escalation path when something goes wrong. Governance that exists only as a document with no assigned authority tends to fail exactly when it is needed, because nobody is sure they are allowed to act.

## Human oversight

Oversight should specify who reviews what, under which conditions and with what authority. A meaningful oversight design answers four questions: what is the reviewer actually shown (raw sources, or just polished output); how much time do they realistically have; what happens if they say no (can they actually block release, or is rejection just recorded); and what triggers escalation beyond routine review (a threshold, a flagged risk category, a stakeholder request). Oversight that cannot answer these questions is a formality, not a control — and formal-but-empty oversight is arguably worse than no oversight, because it creates false assurance.

## Controls by design

Controls should be embedded in architecture, workflow and operations rather than added as paperwork after deployment. A control embedded in architecture — access permissions enforced at the data layer, an approval gate that blocks release until a reviewer signs off in the system itself — cannot be skipped under deadline pressure the way a documented-but-unenforced policy can. Retrofitting controls after deployment is both more expensive and less reliable, because it usually means adding a manual step to a process that was not designed to accommodate it.

## Regulatory frameworks relevant to AI consulting engagements

Two regulatory regimes are especially relevant to a European AI consulting engagement in 2026, and a consultant should be able to raise the right questions about both — without pretending to give legal advice.

**The EU AI Act.** The Act uses a risk-tier system. Practices in the "unacceptable risk" tier (for example, certain forms of social scoring or manipulative systems) are prohibited outright. "High-risk" systems — broadly, AI used in specified contexts such as employment decisions (recruitment, promotion, termination), access to essential services (including credit scoring), education, law enforcement and certain safety components — carry the heaviest obligations: risk management systems, data governance requirements, technical documentation, human oversight design, accuracy and robustness testing, and conformity assessment before deployment. "Limited-risk" systems carry transparency obligations, such as disclosing that a user is interacting with an AI system or that content is AI-generated. "Minimal-risk" systems carry no obligations under the Act beyond generally applicable law. The Act's obligations are phased in over time rather than applying all at once, so the compliance timeline for a specific system depends on which tier it falls into and when that tier's obligations come into force — this is a detail a consultant should verify against the current official timeline rather than assume.

Applied to Northstar: a system that only drafts and retrieves proposal text is very unlikely to be "high-risk" under the Act as currently understood. But the tiering is about the use case, not the underlying technology, so the classification can change if the scope changes. If Northstar's staff directory data were used to influence staffing or promotion decisions, or if the system were extended toward automated pricing that functioned like a credit or commercial-risk decision (as event inject 6 gestures toward, with its request for automated pricing recommendations), the system could move toward a higher-risk classification with materially heavier obligations. Scope changes are therefore not just a project-management issue at Northstar — they can be a regulatory-classification issue, and a consultant should flag that connection explicitly when a sponsor proposes expanding scope late in an engagement.

**GDPR considerations.** Several GDPR concepts apply directly to an AI system built on Northstar's data: lawful basis (what legal ground justifies processing personal data such as CRM contact records or staff-directory entries through the system), data minimisation (whether the design uses only the personal data actually needed, rather than granting broad retrieval access to sources that happen to contain personal data as a byproduct), cross-border transfer (whether hosting or model-provider infrastructure moves personal data outside the regions Northstar's constraints specify as approved), and Data Protection Impact Assessments, which are typically required when processing is likely to result in high risk to individuals — a determination the DPO, not the project team, is positioned to make. Northstar's DPO stakeholder is explicitly concerned with "data sources, personal data, cross-border processing and retention," which maps directly onto these four concepts, and a consultant should treat that stakeholder's sign-off as a gate rather than a courtesy consultation.

These summaries describe the general shape of both frameworks accurately at a high level, but regulatory detail changes and application to a specific system depends on facts a fictional case cannot fully supply. Learners and practitioners must verify current legal requirements with qualified counsel before relying on any specific compliance conclusion; nothing in this course is legal advice.

## Applying the ideas to Northstar

Applying risk categories to Northstar means going past "this could be risky" to naming which category is in play and who owns it. Confidentiality risk sits with the CISO and maps to the delivery repository's project-varying access; privacy risk sits with the DPO and maps to the CRM and staff directory; legal exposure sits partly with Legal (mentioned in the current process as reviewing "selected opportunities") and maps to the near-miss in event inject 7, where an old client name almost went out in a live external proposal — a confidentiality and reputational-harm event rolled into one.

Security threats map onto the case with unusual precision: event inject 2 (a test user probing a restricted client folder) is a live test of excessive-permissions and data-leakage risk; the CISO's stated concerns list prompt injection and audit evidence by name. Applying "controls by design" here means the access boundary needs to be enforced at the data and orchestration layer, not promised in a policy document Northstar's policy repository — itself flagged as having "multiple versions" — may not even be able to state consistently.

Human oversight applied to Northstar is the constraint "a human must approve every external proposal," tested directly by event inject 4, where senior consultants refuse to review because they believe the system should own accuracy. A design team applying this lecture's four oversight questions would need to decide, before that inject happens in a live pilot, what the reviewer sees, how much time they have, whether they can actually block release, and what escalates beyond them — because "a human must approve" without those answers is exactly the kind of formal-but-empty oversight this lecture warns against.

## Questions for reflection

- For a Northstar proposal-drafting design, which risk category (confidentiality, privacy, integrity, legal exposure, reputational harm, operational dependency) is currently least controlled, and who should own closing that gap?
- Walking through event inject 2, does the design's access control operate at the data layer, the retrieval layer, or only as an instruction to the model — and which of those would actually have stopped the probe?
- What would you need to know to state confidently whether a given Northstar AI use case is "high-risk" under the EU AI Act, and who should make that determination?
- What lawful basis would justify Northstar's system processing CRM and staff-directory personal data, and is that a question the project team can answer without the DPO?
- If event inject 4 occurred in a real Northstar pilot, would the "human must approve" control as currently designed survive it, or would it collapse into rubber-stamping?

## Common misconceptions

- Governance blocks innovation.
- A disclaimer transfers accountability to users.
- Human-in-the-loop is meaningful without defined authority.

## Summary

AI risk is not one thing to "address" but a set of distinct categories — confidentiality, privacy, integrity, safety, legal exposure and others — each needing its own owner and control, and security threats specific to AI systems arise largely from the model's difficulty distinguishing trusted instructions from untrusted input. Governance and human oversight only function as real controls when they specify a named authority, adequate time and the power to block release; anything less is paperwork. Regulatory frameworks such as the EU AI Act's risk tiers and GDPR's core obligations give this general discipline concrete, checkable form, but applying them correctly to a specific system requires qualified legal judgement, not just familiarity with this lecture.
