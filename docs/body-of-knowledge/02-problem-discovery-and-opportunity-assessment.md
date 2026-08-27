# Knowledge Area 2: Problem Discovery and Opportunity Assessment

## Definition and purpose

Problem Discovery and Opportunity Assessment covers the disciplines a consultant applies
before any AI system is designed or built: establishing what role they are actually playing,
understanding how work currently happens, and determining whether an AI intervention is the
right response to a stated request. Competence in this knowledge area is what separates a
consultant who can defend a recommendation with evidence from one who is executing whatever
solution a client announced first.

A practitioner needs this knowledge area because the point of maximum risk in an AI
engagement is often the earliest one: accepting a client's named solution (a chatbot, an
agent, a copilot) as the brief, rather than treating it as a hypothesis to test against
evidence of how the underlying process actually works. Errors made at this stage — mapping
an idealised process instead of the real one, treating a stakeholder's belief as an observed
fact, or skipping past a straightforward non-AI fix in favour of a more exciting build — are
expensive to correct later and are frequently invisible until a pilot fails to produce the
evidence a sponsor needs. This knowledge area equips a practitioner to hold the underlying
business problem separate from any named technology, gather and classify evidence rigorously,
and reach a defensible, scored recommendation about where AI is, and is not, the right answer.

## Scope

**In scope:**
- Defining consulting roles and boundaries (diagnosis, design, implementation oversight,
  assurance, capability transfer) and stating them explicitly
- Reframing solution-led client requests into business questions and named problems
- Structured discovery conversation technique and question design
- Classifying evidence as observed fact, stakeholder belief, or untested assumption
- Mapping current-state business processes, including invisible and undocumented work
- Identifying bottlenecks, rework, delays, exceptions and handoffs
- Establishing measurable process baselines before any intervention
- Generating multiple candidate interventions for a given business problem, including non-AI
  options
- Testing AI suitability (technical fit) and organisational readiness (safe deliverability)
  as separate questions
- Weighing value, feasibility, delivery risk and regulatory burden in a transparent,
  discussable way
- Sorting assessed opportunities into recommendation categories (act now, investigate,
  improve the process first, use conventional automation, do not pursue)

**Out of scope:**
- Formally scoping, pricing and contracting the resulting engagement — this is Knowledge
  Area 3 (Engagement Scoping and Delivery), which begins once an opportunity has been
  selected
- Designing the technical architecture, data flows or model choices for a selected
  opportunity — this is Knowledge Area 4 (Solution Architecture and Design)
- Detailed regulatory classification and compliance programme design — this knowledge area
  treats regulatory burden as an input to prioritisation, not as a compliance methodology in
  its own right
- Ongoing governance and operational monitoring of a live AI system, which belongs to later
  knowledge areas covering governance and operations

## Topics

### 2.1 The AI Consultant's Role

**Definition**

The AI Consultant's Role concerns how a consultant establishes what kind of engagement they
are running, and disciplines themselves to diagnose a client's actual problem before
accepting a proposed technical solution. It combines role clarity (what the consultant owns
and does not own) with the practical skill of structured discovery.

**Key concepts**

- Distinct consulting functions — diagnosis, design, implementation oversight, assurance and
  capability transfer — that are meaningfully different jobs requiring different scope
  statements
- Scope creep and unclear accountability as a direct consequence of a consultant being vague
  about which function they are performing
- The tendency for clients to name a visible technology (chatbot, agent, copilot) rather than
  an invisible process problem, because the technology is easier to talk about in an
  executive meeting than the underlying deficiency
- Structured discovery questions organised around frequency, volume, delay, error, impact,
  users, exceptions, data and existing workarounds
- The sequencing effect: asking about frequency and volume before asking about desired
  features anchors the conversation to evidence rather than aspiration
- The three-way classification of information gathered in discovery: observed fact
  (verified, ideally measured), stakeholder belief (confidently asserted, may be inaccurate),
  and untested assumption (an unstated gap filled in without evidence)
- Professional judgement expressed as the willingness to say no, recommend a simpler
  alternative, or name where specialist expertise outside the consultant's own is required,
  paired with a specific, actionable reason rather than a vague risk claim

**Competency statements**

Foundation level — a practitioner should be able to:
- Define and distinguish the five consulting functions (diagnosis, design, implementation
  oversight, assurance, capability transfer)
- Explain why a client's named technology request is not the same as a defined business
  problem
- List the categories of structured discovery questions (frequency, volume, delay, error,
  impact, users, exceptions, data, workarounds) and give an example of each
- Distinguish an observed fact from a stakeholder belief and from an untested assumption when
  given a sample statement
- Identify, in a written scope statement, whether the consultant's boundaries are stated
  explicitly or left ambiguous

Practitioner level — a practitioner should be able to:
- Conduct a discovery conversation that reframes a solution-led request into a named business
  question, using sequencing that establishes evidence before eliciting feature preferences
- Classify a full set of stakeholder statements from a real or case-based engagement into
  fact, belief and assumption, and explain how each classification would change scope or
  design decisions
- Judge when to decline part of a requested engagement (for example, refusing to own a
  governance function with no named owner) and articulate the reasoning in terms a client
  can act on
- Recommend against a client's proposed solution, in writing, with a specific reason and a
  named alternative, in a situation where evidence does not support the original request
- Evaluate a draft engagement scope for ambiguity about which consulting function is being
  performed, and rewrite it to make ownership explicit

**Common pitfalls**

- Accepting the client's proposed solution as the problem statement instead of treating it
  as one hypothesis to test
- Using technical language to project credibility rather than to convey information
- Treating every discovery call as an opportunity to close a sale rather than to gather
  evidence
- Leaving consulting role boundaries implicit, which allows scope to drift informally until
  accountability becomes unclear
- Recording a stakeholder's confident assertion as an established fact without seeking
  corroborating evidence

### 2.2 Business Process Discovery

**Definition**

Business Process Discovery is the practice of mapping how work actually happens — including
the exceptions, handoffs and undocumented workarounds that formal process descriptions
typically omit — and establishing a measurable baseline before proposing any technology
intervention.

**Key concepts**

- The components of a genuine current-state map: triggers, activities, decisions, handoffs,
  exceptions and outputs, as distinct from an idealised "happy path" map that only shows the
  sequence that works when nothing unusual happens
- Handoffs as a disproportionate source of delay and information loss, because responsibility
  for the work moves between people or teams at exactly those points
- Invisible work: quality control and workarounds that live in spreadsheets, inboxes,
  personal notes and informal habits rather than in any documented procedure, and that
  discovery relying only on documented process descriptions will miss entirely
- The risk of designing an AI system that duplicates an informal safeguard, or removes one,
  because nobody surfaced it during discovery
- Process evidence collected as ranges or distributions (for example, "thirty minutes to
  several hours") rather than single-point estimates, because single estimates are
  systematically biased toward the typical case and understate personal contributions to
  rework
- Rare but high-impact exceptions as the situations an AI system is structurally least
  equipped to handle well, because they are underrepresented in the patterns a model has
  learned or the content it retrieves
- The risk that a redesign improves aggregate metrics while making exception-case outcomes
  worse, because exceptions that used to receive careful manual attention now receive the
  same uniform treatment as everything else
- A documented baseline — metric, measurement method, time period and known data
  limitations — as the only way to make a later claim of improvement falsifiable rather than
  asserted

**Competency statements**

Foundation level — a practitioner should be able to:
- Define the six components of a current-state process map (triggers, activities, decisions,
  handoffs, exceptions, outputs)
- Explain why a process map showing only the happy path is not a valid current-state map
- Give examples of where invisible work is likely to live in a typical office process
  (spreadsheets, inboxes, personal checklists)
- Distinguish a single-point time estimate from a range or distribution, and explain why the
  distinction matters for process discovery
- State the four elements a credible process baseline must document (metric, method, time
  period, known limitations)

Practitioner level — a practitioner should be able to:
- Produce a current-state process map from primary evidence (interviews, documents, logs)
  that includes handoffs and at least one exception path, not only the standard sequence
- Identify specific points in a documented process description where invisible work is
  likely to be hiding, and propose a discovery method (interview, shadowing, log analysis)
  to surface it
- Evaluate whether a proposed AI intervention addresses the typical case, the worst case, or
  neither, given a stated range of process evidence
- Judge whether a given exception path in a process is adequately represented in available
  evidence, and identify the risk of designing around it without further investigation
- Design a baseline measurement plan for a specific process that would allow a stakeholder
  who distrusts assumed savings to evaluate a later claim of improvement on its evidence

**Common pitfalls**

- Treating the documented process as the real process, rather than one incomplete
  description of it
- Assuming average handling time describes every case, when the underlying data is a wide
  range
- Deferring exception handling to "after launch," rather than treating it as a design
  constraint from the start
- Mapping a clean, linear process with no branches, which by definition omits the exception
  and workaround paths that matter most
- Skipping baseline measurement and relying on stakeholder recollection to support a later
  claim of improvement

### 2.3 Assessing AI Opportunities

**Definition**

Assessing AI Opportunities is the practice of converting a vague or solution-led request into
a defensible, prioritised recommendation, using a repeatable four-move sequence — reframe,
test fit, weigh, recommend — that separates technical suitability, organisational readiness,
and commercial and regulatory attractiveness into distinct, explicit judgements rather than
one collapsed impression.

**Key concepts**

- **Move 1 — Reframe:** restating the client's request as a named business problem with no
  mention of AI, then generating at least three candidate interventions before favouring any
  one of them, so that non-AI alternatives are named and considered rather than assumed away
- **Move 2 — Test fit:** evaluating suitability (could a model plausibly do this task well,
  given available patterns, representable inputs and manageable uncertainty) and readiness
  (can the organisation deliver this safely right now, given data, ownership, process
  stability, integration and adoption conditions) as two separate questions that frequently
  pull apart — a highly suitable use case can still be a high-risk engagement due to low
  readiness
- The distinction between AI assistance (a model producing a first pass subject to review)
  and AI autonomy (a model's output used without review), and why suitability for one does
  not imply suitability for the other
- **Move 3 — Weigh:** scoring value against feasibility, delivery risk and regulatory burden,
  with the weighting made visible so that disagreement between stakeholders can be discussed
  as a difference in priorities rather than hidden inside a single number
- Regulatory classification (for example, under a framework such as the EU AI Act) as a
  commercial variable that changes cost and time even for a small pilot, independent of
  technical feasibility — two technically identical use cases can carry very different
  compliance burden depending on classification, and that burden belongs in the
  prioritisation conversation itself
- **Move 4 — Recommend:** sorting every assessed candidate into one of five categories — act
  now, investigate, improve the process first, use conventional automation, or do not pursue
  — with "improve the process first" and "use conventional automation" treated as valid,
  frequently correct outcomes rather than failures to find an AI use case
- A numeric opportunity score as a discussion aid that structures where reviewers disagree,
  not as an objective, final verdict

**Competency statements**

Foundation level — a practitioner should be able to:
- Name and define each of the four moves (reframe, test fit, weigh, recommend) in the correct
  order
- Explain why suitability and readiness are assessed as separate questions rather than one
  combined judgement
- List the four factors weighed in Move 3 (value, feasibility, delivery risk, regulatory
  burden)
- Name the five recommendation categories used in Move 4 and give an example situation for
  each
- Explain why regulatory classification affects an opportunity's commercial attractiveness
  independent of its technical feasibility

Practitioner level — a practitioner should be able to:
- Reframe a stated technology request as a named business problem, with no reference to AI,
  and generate at least three genuinely distinct candidate interventions, including at least
  one non-AI option
- Assess a candidate intervention's suitability and readiness separately, and identify
  specific readiness gaps (for example, incomplete source data, no named data owner, unstable
  upstream process) that would make an otherwise suitable use case high-risk to deliver
  immediately
- Apply an explicit, stated weighting across value, feasibility, delivery risk and regulatory
  burden to a set of candidate opportunities, and explain how a different, equally reasonable
  weighting could change the resulting priority order
- Recommend "improve the process first" or "use conventional automation" over "act now" for a
  specific candidate, and defend that recommendation against pressure to build the more
  exciting AI solution
- Identify a scope change to an assessed opportunity (for example, adding an unreviewed
  automated decision) that would shift its regulatory risk classification, and flag the
  consequence for the recommendation before the change is implemented

**Common pitfalls**

- Assuming the highest theoretical value opportunity should always win, without weighing
  feasibility, delivery risk or regulatory burden against it
- Treating a numeric opportunity score as objective truth rather than as a structured basis
  for discussion
- Assuming low-risk pilots do not need to demonstrate strategic relevance
- Accepting a client's named solution (for example, "a chatbot") as the frame for assessment,
  rather than reopening the question of which intervention actually fits the underlying
  problem
- Recommending "act now" on the basis of suitability alone, without naming the specific
  readiness gaps that would put an immediate delivery at risk

## Relationship to other knowledge areas

Problem Discovery and Opportunity Assessment depends on the shared technical vocabulary
established in Knowledge Area 1 — practitioners need common, precise terms (for example, what
constitutes a model, retrieval, human-in-the-loop review, or a hallucination) to translate
discovery findings and readiness gaps into terms a technical team, a client sponsor and a
regulator can all evaluate. In the other direction, this knowledge area's output — a named
business problem, a validated current-state understanding, and a scored, categorised
recommendation — is the direct input to Knowledge Area 3, Engagement Scoping and Delivery,
where a selected opportunity is turned into a formally scoped, priced and resourced
engagement. A practitioner who has not completed the discipline in this knowledge area has
nothing defensible to scope in Knowledge Area 3.

## Curriculum mapping

| BoK topic | Curriculum module(s) | Key templates |
|---|---|---|
| 2.1 The AI Consultant's Role | [Lecture 5: The AI Consultant's Role](../../curriculum/05-consultant-role/README.md) | [Discovery Call Guide](../../templates/discovery/discovery-call-guide.md), [Assumption Log](../../templates/discovery/assumption-log.csv) |
| 2.2 Business Process Discovery | [Lecture 6: Business Process Discovery](../../curriculum/06-business-process-discovery/README.md) | [Process Map Guide](../../templates/process/process-map-guide.md), [Process Inventory](../../templates/process/process-inventory.csv) |
| 2.3 Assessing AI Opportunities | [Lecture 7: Assessing AI Opportunities](../../curriculum/07-assessing-ai-opportunities/README.md) | [AI Opportunity Matrix](../../templates/opportunity-assessment/ai-opportunity-matrix.csv), [Opportunity Recommendation](../../templates/opportunity-assessment/opportunity-recommendation.md) |

## References

- **The Trusted Advisor** — David H. Maister, Charles H. Green, Robert M. Galford (20th
  anniversary edition, Simon & Schuster).
  <https://www.simonandschuster.com/books/The-Trusted-Advisor-20th-Anniversary-Edition/David-H-Maister/9781982157104>
- **"AI Is Changing the Structure of Consulting Firms"** — David S. Duncan, Tyler Anderson
  and Jeffrey Saviano, Harvard Business Review (September 2025).
  <https://hbr.org/2025/09/ai-is-changing-the-structure-of-consulting-firms>
- **Fundamentals of Business Process Management** (2nd edition) — Marlon Dumas, Marcello La
  Rosa, Jan Mendling, Hajo A. Reijers (Springer).
  <https://fundamentals-of-bpm.org/>
- **"A new year's resolution for leaders: Redesign work for people and AI"** — McKinsey
  Global Institute.
  <https://www.mckinsey.com/mgi/media-center/a-new-years-resolution-for-leaders-redesign-work-for-people-and-ai>
- **"How to Choose Your First AI Project"** — Thomas H. Davenport, Harvard Business Review.
  <https://store.hbr.org/product/how-to-choose-your-first-ai-project/H04S3S>
- **Winning With AI** — MIT Sloan Management Review and Boston Consulting Group (annual
  research project).
  <https://sloanreview.mit.edu/projects/winning-with-ai/>
