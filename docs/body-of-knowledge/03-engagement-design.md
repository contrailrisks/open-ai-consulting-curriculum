# Knowledge Area 3: Engagement Design

## Definition and purpose

Engagement Design is the discipline of turning a validated opportunity into a piece of work
that can be committed to: bounded in scope, measurable against a defined outcome, and priced
in a way that names who carries which risk. It sits between opportunity assessment, which
establishes that a problem is worth solving, and technical delivery, which solves it. A
competent AI consultant needs this knowledge area because AI engagements fail as often from
poor engagement design as from poor technical execution — a technically sound system built
against a vague outcome, an unbounded scope, or a commercial structure that hides uncertainty
will still be judged a failure by the client that paid for it.

This knowledge area treats outcomes, scope, success criteria and commercial terms as
interdependent, not as separate paperwork exercises. An outcome statement without a measurable
success criterion cannot be evaluated. A scope document without stated client obligations
cannot actually bound an engagement. A commercial model chosen without regard to genuine
uncertainty in the underlying data or technology transfers risk blindly rather than
deliberately. A practitioner in this area is expected to produce documents — charters, scope
statements, proposals — that make assumptions and trade-offs visible enough for another party
to challenge them, rather than documents that merely look complete.

## Scope

**In scope:**

- Writing outcome statements that describe client-experienced change rather than consultant
  activity
- Defining measurable, attributable success and acceptance criteria tied to a baseline
- Documenting scope boundaries: inclusions, exclusions, deferred items and client obligations
- Distinguishing pilot scope from production scope and stating a genuine definition of done
- Comparing commercial models (fixed price, time and materials, milestones, retainers, managed
  services) by how each allocates risk
- Structuring and pricing paid discovery as a distinct engagement
- Pricing under genuine uncertainty by stating assumptions and contingencies explicitly
- Drafting commercial boundaries: change control (including vendor-driven change), intellectual
  property, warranties, and exit and handover terms

**Out of scope:**

- Identifying and prioritising the underlying business opportunity — that is Knowledge Area 2
  (Opportunity Assessment); Engagement Design begins once an opportunity has already been
  selected
- Designing the technical architecture, workflow or agent pattern that will deliver the
  outcome — that is Knowledge Area 4 (Solution Architecture); Engagement Design states what
  outcome and constraints the architecture must satisfy, not how it satisfies them
- Building the evaluation framework or quantifying business impact in detail, and the deeper
  economics of AI cost and value — that belongs to Knowledge Area 5; Engagement Design sets the
  success criteria that later evaluation work will test against, but does not design the
  measurement instruments themselves

## Topics

### 3.1 Outcomes, Scope and Success Criteria

**Definition**

This topic covers the practice of converting a selected opportunity into a bounded, testable
engagement: an outcome statement that names the change a client will experience, success
criteria that can be judged from evidence rather than opinion, and a scope document that states
what is included, excluded, deferred and required of the client.

**Key concepts**

- The distinction between an activity ("build an AI assistant") and an outcome ("reduce the
  time a proposal lead spends locating and validating reusable content") — activities can be
  completed while outcomes are missed
- Well-formed versus weak outcome statements: a well-formed statement names who experiences the
  change, what the change is, and how it would be noticed; a weak one is vague enough that
  almost any delivered system could claim to satisfy it
- Measurability and attribution in success criteria: a criterion is not precise enough if two
  reasonable people, looking at the same end-of-pilot data, could disagree about whether it was
  met
- The role of a baseline captured before the intervention, without which an observed
  improvement is a claim rather than evidence
- Scope boundaries as three distinct categories: included, excluded, and deferred — deferred
  items are acknowledged as valuable but intentionally pushed to a later phase, and are a
  frequent re-entry point for scope creep because they are never fully closed off
- Scope documents must also state client obligations (data access, subject-matter expert time,
  sign-off authority), not only consultant deliverables
- The distinction between pilot and production scope: a pilot tests a small number of named
  assumptions under controlled conditions; production requires reliability, security,
  operations and ownership that a successful pilot does not by itself demonstrate
- Definition of done covering functional, quality, control and documentation conditions, plus
  an explicit statement of what a pilot's "done" does not mean, so a successful pilot is not
  silently reinterpreted as approval to go to production

**Competency statements**

Foundation level — a practitioner should be able to:

- Define the difference between an activity statement and an outcome statement, and identify
  which one a given sentence is
- Explain why a success criterion needs a baseline and an attribution plan, not just a target
  number
- Distinguish "excluded" from "deferred" in a scope document and explain why the distinction
  matters
- Identify the client-side obligations that belong in a scope document, separate from
  consultant deliverables
- Explain why a pilot's success does not by itself demonstrate production readiness

Practitioner level — a practitioner should be able to:

- Rewrite a client's technology-framed request as a testable outcome statement that a
  non-technical sponsor would recognise as describing what they actually want
- Draft success criteria for a given scenario and identify which ones would be hardest to
  attribute cleanly to the intervention versus other causes, then tighten them
- Write a scope document that would make a plausible future scope-creep request visibly out of
  bounds, by pointing to specific language already in the document
- Judge, for a given engagement, what evidence is missing to establish a baseline, and design
  how to capture it before the intervention begins rather than after
- Draft a definition of done that includes an explicit statement of what "done" does not mean,
  calibrated to the engagement's actual risk (for example, human approval requirements that
  cannot be silently dropped after a successful pilot)

**Common pitfalls**

- Treating a prototype as though it were a small production system, rather than recognising
  that a controlled pilot has not demonstrated reliability under untrained users, adversarial
  input or content drift
- Assuming flexible scope is always client-friendly, when in practice unbounded scope removes
  the ability to say no to legitimate mid-engagement expansion and erodes the engagement's
  economics
- Equating success with stakeholders liking a demonstration, rather than with a measurable,
  attributable change against a baseline
- Writing a scope document that lists only consultant deliverables, leaving client obligations
  as unstated assumptions the engagement later fails on
- Writing an outcome statement that still contains a technology name or solution description,
  which produces success criteria that measure whether something was built rather than whether
  anything changed

### 3.2 Commercial and Delivery Models

**Definition**

This topic covers how an AI engagement is commercially structured: choosing among pricing and
delivery models based on how each allocates risk, pricing genuine uncertainty explicitly rather
than absorbing it silently, treating discovery as a distinct paid phase, and setting commercial
boundaries — change control, intellectual property, warranties and exit terms — that address
risks specific to AI delivery.

**Key concepts**

- Common commercial models — fixed price, time and materials, milestones, retainers, managed
  services — and how each allocates estimation and delivery risk between consultant and client
- The principle that no commercial model removes uncertainty; each one only decides who carries
  it, and that allocation should be a deliberate choice, not a default
- Paid discovery as a distinct engagement with its own deliverable that the client keeps even if
  they do not proceed, as opposed to discovery folded silently into the first phase of build
  work or given away as free pre-sales effort
- Pricing uncertainty by stating assumptions and contingencies explicitly in the proposal (for
  example, an assumption about data completeness with a stated response if it proves false),
  rather than building an invisible buffer into a single number
- Change control as needing to address two distinct categories of change: client-requested
  scope change, and change in the underlying model or vendor service that the consultant does
  not control and that happens on a timeline the consultant does not set
- Exit and handover terms that state how a solution can be operated, transferred or
  discontinued, including a named owner for post-delivery model evaluation and prompt or
  configuration changes

**Competency statements**

Foundation level — a practitioner should be able to:

- Explain how fixed price, time and materials, and milestone structures each allocate risk
  differently between consultant and client
- Explain why no commercial model eliminates uncertainty, only reallocates who bears it
- Define paid discovery and explain what makes it a distinct, separately valuable deliverable
  rather than free pre-sales work
- Identify the two categories of change a change-control clause needs to address in an AI
  engagement, and explain why standard client-change-only clauses miss one of them
- Explain why exit and handover terms need a named owner for post-delivery model evaluation

Practitioner level — a practitioner should be able to:

- Evaluate a given engagement's uncertainty profile (for example, unknown data quality) and
  judge which commercial model is appropriate, explaining who it puts the risk on and why that
  is defensible
- Draft a pricing rationale that states the specific assumptions a price depends on and the
  contingency response if an assumption proves wrong, rather than a single undifferentiated
  number
- Negotiate or justify a separately priced discovery phase when build-phase pricing would
  otherwise require pricing unpriced risk
- Draft a change-control clause that covers a vendor-side or model-side change alongside a
  client-requested scope change
- Judge, from a set of engagement constraints, where commercial terms need to name an explicit
  owner (for example, of post-pilot model evaluation) rather than leaving that as an unstated
  assumption

**Common pitfalls**

- Believing value pricing means charging the highest amount possible, rather than pricing based
  on demonstrated or credible value to the client
- Believing fixed price removes uncertainty, when it only moves the estimation risk onto the
  consultant, who then either absorbs unexpected effort or renegotiates
- Assuming support is automatically included after delivery, when a defined post-delivery
  support or evaluation owner has to be named explicitly or the gap will surface after the
  engagement ends
- Treating discovery as a free scoping call rather than a paid deliverable, which also removes
  the client's incentive to provide access and attention during discovery
- Writing change-control language that anticipates only client-requested scope changes, leaving
  no clause for vendor- or model-driven changes that are common in AI delivery specifically

## Relationship to other knowledge areas

Engagement Design depends on Knowledge Area 2 having already produced a validated, prioritised
opportunity; without that input there is nothing to bound or price. What this knowledge area
produces — an outcome statement, success criteria, a scope boundary and a commercial structure
— becomes a constraint on everything downstream. Knowledge Area 4 (Solution Architecture) must
design within the scope, timeline and technical constraints stated here, and cannot expand
scope on its own authority once a definition of done has been agreed. Knowledge Area 5
(Evaluation and Economics) inherits the success criteria and baseline defined here as the
target it must measure against; if a success criterion from Engagement Design is not genuinely
measurable or attributable, no amount of downstream evaluation rigour can repair that gap.

## Curriculum mapping

| BoK topic | Curriculum module(s) | Key templates |
|---|---|---|
| 3.1 Outcomes, Scope and Success Criteria | [Lecture 8: Outcomes, Scope and Success](../../curriculum/08-outcomes-scope-success/README.md) | [Project Charter](../../templates/engagement/project-charter.md), [Acceptance Criteria](../../templates/engagement/acceptance-criteria.csv), [Scope and Assumptions](../../templates/engagement/scope-and-assumptions.md) |
| 3.2 Commercial and Delivery Models | [Lecture 9: Commercial and Delivery Models](../../curriculum/09-commercial-delivery-models/README.md) | [Statement of Work](../../templates/engagement/statement-of-work.md), [AI Business Case](../../templates/economics/ai-business-case.csv) |

## References

- **The GenAI Divide: State of AI in Business 2025** — MIT NANDA (Project NANDA, MIT Media Lab).
  <https://github.com/aidecentralized/nandapapers/blob/main/v0.1%20State%20of%20AI%20in%20Business%202025%20Report.pdf>
  A 2025 study finding most enterprise generative AI pilots deliver no measurable P&L impact;
  directly relevant to why scoping and success criteria matter. Findings are based on a
  specific sample and period (January to June 2025) — treat as directional, not universal.
- **PMBOK Guide** — Project Management Institute. <https://www.pmi.org/standards/pmbok>
  The standard reference for scope management as a discipline: defining what is, and is not,
  included in a project. Useful grounding for scoping AI engagements specifically. The full
  text requires a PMI account or purchase.
- **"AI Is Driving A Shift Towards Outcome-Based Pricing"** — Andreessen Horowitz (December 2024
  Enterprise Newsletter).
  <https://a16z.com/newsletter/december-2024-enterprise-newsletter-ai-is-driving-a-shift-towards-outcome-based-pricing/>
  Argues that AI is pushing software and services pricing away from seat-based models towards
  pricing on outcomes or usage; directly relevant to structuring AI engagement commercials.
- **Value-Based Fees** (3rd edition) — Alan Weiss.
  <https://alanweiss.com/shop/books/hardcover/value-based-fees-3rd-edition/>
  A long-standing practitioner guide to pricing consulting engagements on value delivered
  rather than time spent; a useful counterpoint to time-and-materials defaults.
- **"Towards agile commercial models: balancing control and innovation"** — Thoughtworks
  Australia.
  <https://www.thoughtworks.com/en-au/insights/articles/towards-agile-commercial-models-balancing-control-and-innovation>
  A practical discussion of how to match commercial and contract structure to the risk and
  uncertainty profile of the work, directly applicable to scoping AI delivery.
