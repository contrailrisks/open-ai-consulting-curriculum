# Alignment with the TOGAF Standard

## Status

This is this project's own analysis, not an Open Group-endorsed mapping. It is written to
support a conversation with The Open Group about whether the Body of Knowledge (BoK) could be
positioned as complementary to their existing standards, following the pattern already used
for IT4IT, ArchiMate and the Digital Practitioner Body of Knowledge (DPBoK). Anyone citing this
mapping externally should verify it against the current TOGAF Standard and TOGAF Library
directly, since both evolve.

## Why complementary, not competing

The Open Group already has a precedent for exactly this kind of relationship: the DPBoK is a
standalone Body of Knowledge, published as its own standard with its own certification track,
and it is not part of TOGAF. It is nonetheless formally cross-referenced from within the TOGAF
Standard itself, in Appendix D, "Using the TOGAF Standard in the Digital Enterprise," which
maps how the two relate for readers who need both. IT4IT follows a similar pattern for IT
service management, describing itself as complementing frameworks including TOGAF rather than
replacing them, with TOGAF plugging into IT4IT's Enterprise Architecture functional component.
ArchiMate follows a third variant: a formal notation, harmonised with TOGAF's content framework
through a dedicated white paper series and a joint practitioner's guide.

This Body of Knowledge proposes to follow the same pattern: a standalone knowledge structure,
scoped to AI consulting practice specifically, that plugs into the TOGAF Architecture
Development Method (ADM) rather than duplicating or replacing it. TOGAF describes how to
develop an enterprise architecture in general. This BoK describes what a practitioner needs to
know to responsibly scope, design, evaluate and deliver one specific, fast-moving class of
system inside that architecture: an AI system. An enterprise architect running the ADM on an
engagement that includes an AI component would use TOGAF to structure the engagement and this
BoK to make the AI-specific decisions inside it well.

## The TOGAF Architecture Development Method, briefly

The ADM has ten components: the Preliminary Phase, and Phases A through H, with Requirements
Management sitting at the centre of the cycle and running continuously across all of them
rather than occupying its own sequential slot.

| Phase | Focus |
|---|---|
| Preliminary Phase | Establish architecture capability, principles and governance |
| Phase A: Architecture Vision | Define scope, stakeholders, vision and business case |
| Phase B: Business Architecture | Model the business architecture |
| Phase C: Information Systems Architectures | Data and application architecture |
| Phase D: Technology Architecture | Technology architecture |
| Phase E: Opportunities and Solutions | Identify delivery vehicles and evaluate options |
| Phase F: Migration Planning | Sequence and plan implementation |
| Phase G: Implementation Governance | Govern the implementation against the architecture |
| Phase H: Architecture Change Management | Manage change to the architecture over time |
| Requirements Management | Continuous, feeds and is fed by every phase |

## Knowledge area to ADM mapping

| BoK knowledge area | Primary ADM alignment | Nature of the alignment |
|---|---|---|
| [KA1: AI Foundations](01-ai-foundations.md) | Preliminary Phase | Shared technical vocabulary and risk categories an architecture team needs before AI-specific principles can be set. Not phase-specific work itself — a precondition for correctly resourcing every later phase. |
| [KA2: Problem Discovery and Opportunity Assessment](02-problem-discovery-and-opportunity-assessment.md) | Phase A; Requirements Management | The four-move opportunity read (reframe, test fit, weigh, recommend) is a discipline for populating Architecture Vision and Requirements Management with tested, evidenced requirements rather than an unexamined stated solution. |
| [KA3: Engagement Design](03-engagement-design.md) | Phase A | Outcome, scope and success-criteria work corresponds to the business case and stakeholder agreement Phase A requires. Commercial and delivery-model decisions correspond to the Architecture Capability Framework's concept of an Architecture Contract — a named agreement about what will be delivered, by whom, and against what acceptance test. |
| [KA4: Architecture and Solution Design](04-architecture-and-solution-design.md) | Phases C and D | The closest analogue to a new architecture domain guide, alongside the existing Business, Data, Application and Technology architectures. Context and knowledge engineering is an information-systems-architecture concern; workflow and agent design plus reliability and controls are technology-architecture concerns specific to AI components. |
| [KA5: Evaluation and Economics](05-evaluation-and-economics.md) | Phases E and F | Evaluation evidence and economic modelling are what Phase E needs to compare opportunities and solutions, and what Phase F needs to build a credible migration and implementation plan. |
| [KA6: Delivery and Sustainment](06-delivery-and-sustainment.md) | Phases G and H | Production readiness, monitoring and change management correspond to Implementation Governance and Architecture Change Management. This knowledge area also has a second, non-TOGAF alignment worth naming explicitly (see below). |

## Where this BoK also reaches past TOGAF

Two parts of the BoK sit outside a clean ADM mapping, and that is worth stating plainly rather
than forcing a fit.

**KA6's operational content (production monitoring, incident response, change management)
overlaps with IT4IT's territory more than TOGAF's.** TOGAF's ADM largely hands off to
operational management once Phase H is reached; IT4IT is the Open Group standard that governs
what happens next. An AI system's operational characteristics — model drift, prompt and data
change, vendor-driven model updates, evaluation-based monitoring rather than only uptime
monitoring — do not map cleanly onto either standard's existing content on their own. This is
a real gap between two established standards, not a redundancy with either, and is arguably
the strongest single case for treating AI-specific delivery and operations as a distinct,
citable body of knowledge rather than an implicit extension of an existing one.

**KA1's governance and risk content extends past architecture governance into system-level
accountability** — permitted-use boundaries, human oversight design, escalation authority. This
is informed by architecture governance but is not the same discipline; it is closer to the
Architecture Capability Framework's Architecture Compliance and Architecture Governance
concepts applied at the level of an individual AI system's operating boundaries rather than the
enterprise architecture as a whole.

## Terminology cross-walk

| TOGAF concept | Nearest BoK equivalent |
|---|---|
| Architecture Vision | [Opportunity Recommendation](../../templates/opportunity-assessment/opportunity-recommendation.md) (KA2) |
| Architecture Contract | [Statement of Work](../../templates/engagement/statement-of-work.md) / [Project Charter](../../templates/engagement/project-charter.md) (KA3) |
| Architecture Requirements Specification | [Scope and Assumptions](../../templates/engagement/scope-and-assumptions.md) (KA3) |
| Architecture Building Block | A component of an [AI Workflow Specification](../../templates/architecture/ai-workflow-specification.md) (KA4) |
| Architecture Compliance | [Reliability and Control Plan](../../templates/risk/reliability-and-control-plan.md) (KA4) plus production evaluation (KA5) |
| Implementation Governance | [Production Readiness Checklist](../../templates/operations/production-readiness-checklist.md) (KA6) |
| Architecture Change Management | [Prompt/Model Change Log](../../templates/operations/prompt-model-change-log.csv) (KA6) |

Terms are not exact equivalents — TOGAF's are enterprise-architecture-general and this BoK's
are AI-engagement-specific — but the cross-walk is intended to let a TOGAF-fluent reader locate
the corresponding BoK artifact quickly.

## What this document does not claim

It does not claim Open Group endorsement, formal cross-referencing from the TOGAF Standard, or
that this mapping has been reviewed by a TOGAF work group. It does not claim that The Open
Group's AI Initiatives group has no work in progress in this area — at the time of writing, no
published ADM-phase-level AI guidance from that initiative could be confirmed, but this should
be checked directly against the current TOGAF Library before relying on the claim. It is a
proposed alignment, offered as a concrete starting point for discussion.

## References

- The Open Group, *TOGAF Standard, 10th Edition* — [opengroup.org/togaf/10thedition](https://www.opengroup.org/togaf/10thedition)
- The Open Group, *TOGAF ADM* — [pubs.opengroup.org/architecture/togaf9-doc/arch/chap05.html](https://pubs.opengroup.org/architecture/togaf9-doc/arch/chap05.html)
- The Open Group, *Using the TOGAF Standard in the Digital Enterprise* (TOGAF Appendix D, DPBoK cross-reference) — [pubs.opengroup.org/togaf-standard/guides/using-the-togaf-standard-in-the-digital-enterprise](https://pubs.opengroup.org/togaf-standard/guides/using-the-togaf-standard-in-the-digital-enterprise/)
- The Open Group, *Digital Practitioner Body of Knowledge Standard* — [opengroup.org/dpbok](https://www.opengroup.org/dpbok)
- The Open Group, *IT4IT and TOGAF: How Do They Fit Together?* — [blog.opengroup.org/2016/09/01/it4it-and-togaf-how-do-they-fit-together](https://blog.opengroup.org/2016/09/01/it4it-and-togaf-how-do-they-fit-together/)
- The Open Group, *How the ArchiMate Language and the TOGAF Standard Complement Each Other* — [help.opengroup.org/hc/en-us/articles/32115987894930](https://help.opengroup.org/hc/en-us/articles/32115987894930-How-the-ArchiMate-Language-and-the-TOGAF-Standard-Complement-Each-Other)
- The Open Group, *AI Initiatives* (Architecture Forum) — [opengroup.org/architecture-form/ai-initiatives](https://www.opengroup.org/architecture-form/ai-initiatives)
