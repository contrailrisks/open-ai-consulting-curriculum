# Knowledge Area 6: Delivery and Sustainment

## Definition and purpose

Delivery and Sustainment covers the work required to take an AI system that has been proven to work and make it actually used, kept running, and responsibly handed over. This includes designing adoption as part of the solution rather than a communication afterthought, operating the system in production with monitoring, change management and incident response, and closing an engagement in a way that transfers real capability rather than documentation alone.

A competent AI consultant needs this knowledge area because the majority of AI project failures documented in practice are not model failures — they are failures of adoption, operational ownership or closure discipline. A system that performs well in evaluation but is never trusted by its users, or that has no defined owner once the consulting team leaves, has not delivered value regardless of its technical quality. This knowledge area treats adoption, operations and handover as engineered outcomes with their own decisions, evidence and failure modes, not as soft add-ons to a technical delivery.

## Scope

**In scope:**
- Assessing stakeholder impact, readiness and participation in AI-enabled workflow change
- Designing communication, training and feedback mechanisms tailored to role-specific risk and accountability
- Defining adoption and behavioural measures, including how to interpret override and exception patterns
- Naming accountability for AI-assisted decisions explicitly, rather than leaving it implicit
- Production readiness assessment across functionality, security, privacy, resilience, evaluation, ownership, documentation and support
- Monitoring design covering service health, cost, usage, errors, evaluation outcomes and control events
- Change management for models, prompts, data, workflows and vendor-initiated changes
- Incident detection, containment, communication, evidence-gathering and recovery for AI-specific failure modes
- Lifecycle planning: replacement, migration, vendor failure, data deletion and decommissioning
- Preparing technical, operational and executive handover materials
- Running and testing knowledge transfer so a named owner can perform the transferred task independently
- Documenting lessons, limitations, accepted risks and unresolved ownership gaps
- Evaluating proposed follow-on work against the client's interest rather than the consultant's

**Out of scope:**
- Designing and validating the evaluation methodology that establishes whether the system works in the first place — this belongs to KA5 (Evaluation and Economics); Delivery and Sustainment consumes that evidence but does not produce it
- Initial architecture, model selection and workflow design — this belongs to KA4 (Architecture and Solution Design)
- Governance frameworks, risk classification and regulatory scoping decisions made at engagement setup — this belongs to KA1 (AI Foundations)
- Business case construction and economic justification — this belongs to KA5 (Evaluation and Economics)
- Discovery, opportunity assessment and initial engagement scoping — this belongs to KA2 (Problem Discovery and Opportunity Assessment) and KA3 (Engagement Design)

## Topics

### 6.1 Adoption and Change

**Definition**

Adoption and change is the discipline of designing how an AI system enters an organisation's workflows so that it is actually used, trusted and sustained — treating stakeholder impact, communication, training and accountability as designed elements of the solution rather than a rollout announcement that follows technical delivery.

**Key concepts**

- Change impact on tasks, decision rights, accountability and perceived job security, with accountability ambiguity as the most consequential and least-discussed effect
- Early participation of users and process owners in shaping workflow, controls and evaluation criteria, distinguished from late participation (a demo followed by a feedback survey), which surfaces objections only after they are expensive to address
- Communication that states what the system does and does not do — the "does not do" half is what prevents both over-trust and under-trust
- Role-specific training reflecting each role's decisions, risks and responsibilities, rather than a single generic session for all users
- Adoption measurement across meaningful use, override patterns, exceptions, quality, support demand and user confidence
- Override rate as a diagnostic requiring interpretation: a high override rate can indicate genuine unreliability or unresolved distrust unrelated to quality, and these require different responses
- Accountability as the central adoption problem: resistance framed as a training or communication gap is often, on inspection, a rational response to an accountability question the organisation has never explicitly decided and stated

**Competency statements**

Foundation level — a practitioner should be able to:
- Define adoption as a designed outcome and distinguish it from a communication or training task
- Explain why accountability ambiguity, rather than lack of skill, is a common root cause of resistance to AI tools
- Distinguish early participation from late participation and explain why the timing changes what participation can influence
- Identify the categories of adoption measures (meaningful use, override patterns, exceptions, quality, support demand, confidence) and what each is meant to reveal
- Identify the "does not do" component of system communication and explain the over-trust and under-trust risks of omitting it

Practitioner level — a practitioner should be able to:
- Assess stakeholder impact and readiness for a specific AI-enabled workflow change and identify which roles carry new or ambiguous accountability
- Design a role-differentiated training plan that reflects the distinct decisions, risks and responsibilities held by different user roles
- Diagnose, from available evidence, whether an observed override rate reflects a genuine quality problem or unresolved distrust, and propose a response appropriate to which it is
- Draft an explicit accountability statement for an AI-assisted workflow that names what a human reviewer is accountable for and what is accepted as a system limitation
- Defend an adoption plan under schedule pressure by identifying which participation activities must not be cut, and explain the resistance risk of cutting them

**Common pitfalls**

- Treating training as a one-time demonstration rather than a role-differentiated, ongoing capability
- Attributing resistance to a lack of AI knowledge when the underlying cause is an undecided accountability question
- Treating high login or usage counts as proof of adoption rather than measuring meaningful use, overrides and quality
- Running participation as a late-stage feedback step on an already-fixed design instead of an early input to workflow and control decisions
- Addressing a vocal accountability conflict while overlooking a quieter, separate concern (such as how output quality changes will be measured against individual performance)

### 6.2 Production Operations

**Definition**

Production operations is the discipline of defining how an AI system will be operated, monitored, changed and retired once it is live — establishing readiness criteria, monitoring that covers quality and control outcomes and not just infrastructure health, change management for every input that can alter system behaviour, and incident response designed for AI-specific failure patterns.

**Key concepts**

- Production readiness as a test of operability, not polish: whether someone other than the system's builders could run it for a month using only its documentation
- Monitoring scope across service health, cost, usage, errors, evaluation outcomes and control events, with evaluation outcomes and control-trigger events (guardrail activations, human overrides) as harder to instrument but more informative than cost and latency dashboards
- Change management applied to models, prompts, data and workflow — including source data and document sets, which change system behaviour as much as a prompt edit but are rarely reviewed with the same rigour because they do not feel like "changing the system"
- Vendor-initiated and provider-initiated change (a model provider altering output behaviour, a vendor changing regional availability) as a change-management category distinct from, and as important as, changes the organisation initiates itself
- Incident management structured around detection, containment, communication, evidence and recovery, with the recognition that AI incidents are frequently discovered downstream (by a client or end user) rather than by an internal alert, which makes retrospective containment — identifying everything else affected by the same root cause — as important as in-the-moment response
- Lifecycle and exit planning (replacement, migration, vendor failure, data deletion, decommissioning) as a living document that becomes more concrete over the system's life, not a one-time artefact written before anyone knows what has accumulated in the system
- Operational logging designed for genuine diagnostic purposes as a design choice that also tends to satisfy human-oversight and record-keeping expectations found in frameworks such as the EU AI Act for higher-risk systems

**Competency statements**

Foundation level — a practitioner should be able to:
- Define production readiness using the "operable by someone other than the builders" test and explain why demo-readiness is a different bar
- List the categories of production monitoring and explain why cost and uptime monitoring alone is insufficient
- Explain why source data and document set changes require the same change-management rigour as prompt or model changes
- Identify the five stages of incident management (detection, containment, communication, evidence, recovery) and describe what each requires for an AI system specifically
- Explain why a managed service does not transfer accountability for a system's behaviour

Practitioner level — a practitioner should be able to:
- Produce a production-readiness assessment for a specific system covering functionality, security, privacy, resilience, evaluation, ownership, documentation and support
- Design a monitoring approach that includes evaluation outcomes and control-trigger events, not only service health and cost, and justify the trade-offs made given team capacity
- Design a change-management process that explicitly covers vendor- and provider-initiated change, not only changes the organisation makes deliberately
- Work through an AI-specific incident end to end — including retrospective containment (finding everything else affected by the same root cause) — and identify what logging would need to exist in advance to support it
- Assess whether proposed monitoring or tooling could realistically be operated by the client's own team, and adjust the design toward standard platform capabilities where custom tooling would create an unsupportable dependency

**Common pitfalls**

- Assuming the application team owns every operational risk, without accounting for vendor, provider and organisational risk that sits outside the build team's control
- Treating latency and uptime monitoring as sufficient evidence that a system is functioning well
- Assuming that using a managed service transfers accountability for the system's behaviour to the vendor
- Writing an exit or decommissioning plan once at project start and never revisiting it as the system accumulates data and dependencies
- Designing an elaborate monitoring dashboard that tracks system health but not output quality or control-trigger events

### 6.3 Handover and Consulting Practice

**Definition**

Handover and consulting practice is the capstone discipline of closing an AI engagement responsibly: assembling a complete handover package, running and testing knowledge transfer against named owners, communicating honestly with executives about what is proven and what remains open, and evaluating any proposed follow-on work against the client's interest rather than the consultant's own. It draws together the evidence, controls and operational discipline established in the rest of the engagement and determines whether that work actually transfers into the client organisation's ongoing ownership.

**Key concepts**

- A complete handover package spanning architecture, controls, evaluation, operating procedures, decision records and training — with decision records (what was tried and rejected, and why) as the component most often omitted and most needed later
- Knowledge transfer as something that must be tested, not merely delivered: the test is whether a named owner can independently perform the transferred task some time later without calling the consultant, not whether a walkthrough meeting took place
- Executive communication at handover that states plainly what worked, what is still unproven, and what decision the organisation still needs to make — an unambiguously positive closing report is either an unusually clean engagement or an incomplete one
- Closure as recording accepted risks, open actions, contractual closure and ownership transfer, with ownership transfer requiring a named person for each control, evaluation cycle and vendor relationship, not an assumption that "the team will figure it out"
- Follow-on work tested against a specific discipline: could the case for it be made to someone whose job is to be skeptical of consultants extending their own engagements
- Unresolved ownership gaps (for example, no business unit having agreed to own ongoing evaluation) as a category of finding that must be surfaced explicitly at closure, not smoothed over, because a system without a named evaluation owner drifts out of view precisely when the consultants who built its evaluation discipline have left
- Capstone framing: handover is where the outputs of every earlier knowledge area are tested for whether they actually transferred — an evaluation approach that was never handed to an owner, an economic case that overstates proven value, or an adoption plan that never resolved an accountability question will all surface as open items here

**Competency statements**

Foundation level — a practitioner should be able to:
- List the components of a complete handover package and explain why decision records are the component most often missing
- Explain the difference between knowledge transfer that has occurred and knowledge transfer that has been tested, and describe what a valid test looks like
- Identify the components of a professional closure record: accepted risks, open actions, contractual closure and named ownership
- Explain why sending documentation, by itself, does not constitute a completed handover
- State the test for legitimate follow-on work and explain why "the client might want more help" is not sufficient justification on its own

Practitioner level — a practitioner should be able to:
- Produce a handover package for a completed engagement that includes decision records explaining what was tried and rejected, not only what was built
- Design and run a knowledge-transfer test that verifies a named owner can independently perform a transferred responsibility, and identify what to do when the test fails
- Write an executive closing communication that states plainly what is proven, what is promising and what remains open, calibrated to a skeptical audience rather than an uncritical one
- Identify an unresolved ownership gap in a system at closure, refuse to treat the engagement as closed until it is either resolved or explicitly accepted as a risk by a named executive, and document that decision
- Evaluate a proposed piece of follow-on work against the client's interest, distinguishing legitimate support for a named, time-bound risk from open-ended dependency

**Common pitfalls**

- Treating the act of sending documentation as equivalent to completing handover
- Assuming a successful pilot should automatically expand, without a distinct decision process for scaling
- Consultants positioning themselves as indispensable rather than transferring capability, whether deliberately or through an incomplete handover
- Allowing an unresolved ownership gap (such as who owns ongoing evaluation) to pass unmentioned in a closing report for the sake of a clean-looking close
- Focusing a retrospective on nostalgia or narrative rather than producing the concrete handover artefacts the client actually needs

## Relationship to other knowledge areas

Delivery and Sustainment depends directly on the evidence KA5 (Evaluation and Reliability) produces: adoption decisions, production monitoring thresholds and handover claims about what is proven all rest on evaluation results generated before this knowledge area's work begins, and KA6 does not re-derive that evidence, it consumes and communicates it honestly. Adoption, operational and closure decisions in KA6 also operate within the governance boundaries and accountability structures established in KA1 (Governance and Risk) — an accountability statement made during adoption, or a change-management process defined during operations, should be consistent with, not a substitute for, the organisation's governance framework. Finally, KA6 closes the loop back to KA2/KA3 (discovery and opportunity assessment): lessons learned, unresolved ownership gaps and honestly reported limitations documented at handover are the evidence base that should inform how a follow-on engagement, or a next AI opportunity at the same client, is scoped and assessed.

## Curriculum mapping

| BoK topic | Curriculum module(s) | Key templates |
|---|---|---|
| 6.1 Adoption and Change | [Lecture 16: Adoption and Change](../../curriculum/16-adoption-change/README.md) | [AI Adoption Plan](../../templates/adoption/ai-adoption-plan.md), [Training Outline](../../templates/adoption/training-outline.md), [Adoption Metrics](../../templates/adoption/adoption-metrics.csv) |
| 6.2 Production Operations | [Lecture 17: Production Operations](../../curriculum/17-production-operations/README.md) | [Production Readiness Checklist](../../templates/operations/production-readiness-checklist.md), [AI Operations Runbook](../../templates/operations/ai-operations-runbook.md), [Incident Template](../../templates/operations/incident-template.md), [RACI](../../templates/operations/raci.csv) |
| 6.3 Handover and Consulting Practice | [Lecture 18: Handover and Consulting Practice](../../curriculum/18-handover-consulting-practice/README.md) | [Executive Readout](../../templates/handover/executive-readout.md), [Handover Pack](../../templates/handover/handover-pack.md), [Lessons Learned](../../templates/handover/lessons-learned.md) |

## References

- **The Prosci ADKAR Model (Prosci).** https://www.prosci.com/methodology/adkar — a widely used, research-derived model for individual-level change relevant to designing adoption as a process rather than a communication task; note Prosci's commercial interest in training and certification around the model.
- **"AI at Work 2025: Momentum Builds, but Gaps Remain" (Boston Consulting Group, 2025).** https://www.bcg.com/publications/2025/ai-at-work-momentum-builds-but-gaps-remain — survey data on training gaps, leadership support and trust as drivers of adoption, relevant to stakeholder readiness assessment and to setting realistic executive expectations at handover; BCG has a commercial interest in AI change-management advisory work.
- **Site Reliability Engineering: How Google Runs Production Systems, edited by Betsy Beyer, Chris Jones, Jennifer Petoff and Niall Richard Murphy (O'Reilly / Google).** https://sre.google/books/ — the foundational text on monitoring, incident response and change management for production systems; apply its operational discipline to AI-specific failure modes rather than expecting AI-specific content.
- **"Hidden Technical Debt in Machine Learning Systems" (D. Sculley et al., Google, NeurIPS 2015).** https://papers.neurips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems.pdf — a peer-reviewed paper explaining why ML systems accumulate maintenance burden differently from traditional software, relevant to planning for model, prompt, data and vendor change over a system's life.
- **The Trusted Advisor by David H. Maister, Charles H. Green and Robert M. Galford (Simon & Schuster, 20th anniversary edition, 2021).** https://www.simonandschuster.com/books/The-Trusted-Advisor-20th-Anniversary-Edition/David-H-Maister/9781982157104 — a consulting classic on the trust equation and durable advisor-client relationships, relevant to closing an engagement responsibly and evaluating follow-on work against the client's interest.
- **NIST AI 600-1, "Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile" (NIST, 2024).** https://www.nist.gov/itl/ai-risk-management-framework — relevant both to workforce trust and role concerns during adoption and to documenting unresolved risks and limitations in handover materials.
