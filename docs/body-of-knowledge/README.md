# Open AI Consulting Body of Knowledge

## What this is

The Body of Knowledge (BoK) is a normative reference for AI consulting practice. It defines
what a competent practitioner should know and be able to do, organised by knowledge area and
topic, independent of any teaching sequence, case study or pacing.

This is a different document from the [curriculum](../../curriculum/). The curriculum teaches
this material through eighteen paced modules built around a single running case. The BoK
states the knowledge and competencies those modules are teaching, in a form suitable for
building a competency framework, a certification exam blueprint, or a comparison against other
bodies of knowledge. Every organisation delivering AI consulting work can use the BoK to define
role expectations without adopting this project's specific teaching method, and every learner
can use it to check coverage regardless of which materials they studied.

This structure follows the convention used by other established bodies of knowledge — PMI's
PMBOK for project management, IIBA's BABOK for business analysis, and IEEE's SWEBOK for
software engineering: knowledge areas, each broken into topics, each topic stating a
definition, the concepts a practitioner must understand, and competency statements at two
levels.

## Competency levels

Each topic defines competencies at two levels:

- **Foundation** — a practitioner can define, explain, distinguish and identify the concept
  correctly. This is necessary but not sufficient to be trusted with client-facing judgement.
- **Practitioner** — a practitioner can apply, evaluate, design and defend a decision using the
  concept under real constraints, including incomplete evidence and competing stakeholder
  interests. This is the level expected of someone leading engagement work unsupervised.

Foundation-level competencies are generally assessable through explanation and structured
questions. Practitioner-level competencies are generally assessable only through reviewing
work product — a memo, a design document, a business case, a completed exercise — because they
require judgement under specific, evidenced circumstances, not recall.

## Knowledge areas

| # | Knowledge area | Topics |
|---|---|---|
| [KA1](01-ai-foundations.md) | AI Foundations | What AI Is and Is Not; How Language Models Work; The AI Application Stack; AI Risk, Security and Governance Fundamentals |
| [KA2](02-problem-discovery-and-opportunity-assessment.md) | Problem Discovery and Opportunity Assessment | The AI Consultant's Role; Business Process Discovery; Assessing AI Opportunities |
| [KA3](03-engagement-design.md) | Engagement Design | Outcomes, Scope and Success Criteria; Commercial and Delivery Models |
| [KA4](04-architecture-and-solution-design.md) | Architecture and Solution Design | Context and Knowledge Engineering; Workflow and Agent Design; Building a Useful Prototype; Reliability and Controls |
| [KA5](05-evaluation-and-economics.md) | Evaluation and Economics | AI Evaluation; AI Economics and Business Impact |
| [KA6](06-delivery-and-sustainment.md) | Delivery and Sustainment | Adoption and Change; Production Operations; Handover and Consulting Practice |

The six knowledge areas follow the natural order of an engagement — foundational knowledge,
then discovery, then engagement design, then solution design, then proof, then delivery — but
they are not a required teaching sequence. An organisation could, for example, assess an
experienced software architect's competence against KA4 alone without requiring KA2 or KA3.

## Curriculum crosswalk

| Knowledge area | Curriculum modules | Curriculum part |
|---|---|---|
| KA1 AI Foundations | [01](../../curriculum/01-what-ai-is/README.md)–[04](../../curriculum/04-risk-security-governance/README.md) | Part I |
| KA2 Problem Discovery and Opportunity Assessment | [05](../../curriculum/05-consultant-role/README.md)–[07](../../curriculum/07-assessing-ai-opportunities/README.md) | Part II |
| KA3 Engagement Design | [08](../../curriculum/08-outcomes-scope-success/README.md)–[09](../../curriculum/09-commercial-delivery-models/README.md) | Part III |
| KA4 Architecture and Solution Design | [10](../../curriculum/10-context-knowledge-engineering/README.md)–[13](../../curriculum/13-reliability-controls/README.md) | Part IV |
| KA5 Evaluation and Economics | [14](../../curriculum/14-ai-evaluation/README.md)–[15](../../curriculum/15-ai-economics-impact/README.md) | Part V |
| KA6 Delivery and Sustainment | [16](../../curriculum/16-adoption-change/README.md)–[18](../../curriculum/18-handover-consulting-practice/README.md) | Part VI |

Each knowledge area document also includes a topic-level curriculum mapping table pointing to
the specific module and templates that develop that topic.

## Alignment with other frameworks

[TOGAF alignment](togaf-alignment.md) proposes how this BoK's six knowledge areas relate to
the TOGAF Architecture Development Method, positioned as complementary rather than competing —
following the same pattern The Open Group already uses for IT4IT, ArchiMate and the Digital
Practitioner Body of Knowledge.

## Terminology

Knowledge area documents use terms as defined in the project [glossary](../../references/glossary.md).
Where a knowledge area introduces a term not already in the glossary, contributors should add
it there rather than defining it locally, so the vocabulary stays consistent across the BoK,
the curriculum and the templates.

## Status and how to contribute

This is a first version, developed directly from the curriculum's module content rather than
from independent practitioner consensus. It has not yet been reviewed by practitioners outside
the project, and it does not yet have an associated conformance or assessment instrument —
the competency statements are written to be assessable, but no exam or graded review process
has been built against them.

Corrections, gaps and proposed new topics can be raised as an issue or RFC, per
[`CONTRIBUTING.md`](../../CONTRIBUTING.md). Changes to knowledge area boundaries or the overall
structure count as a significant change and require an RFC.

## Important limitations

This document is educational and reflects the judgement of this project's contributors. It is
not an accredited standard, a certification, or a substitute for professional legal, security,
regulatory or financial advice. See the root [`README.md`](../../README.md) for the project's
full statement of limitations.
