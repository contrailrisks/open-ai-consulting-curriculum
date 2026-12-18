# Changelog

## 0.5.0 - 2026-12-18

- Added `references/real-world-incidents.md`, a casebook of twelve documented AI incidents
  (including the Air Canada tribunal ruling, the NYC MyCity chatbot, the Deloitte Australia
  report and the EchoLeak prompt injection), each verified against primary or reputable sources
  and mapped to the relevant modules
- Added "Evidence from practice" sections to modules 15 (economics) and 16 (adoption) with
  measured studies: METR's developer RCT, Brynjolfsson et al., Dell'Acqua et al., Klarna's
  reversal, McKinsey and MIT NANDA survey data, automation bias in radiology, the Taobao
  hand-over experiment and the AI voice interviewer field experiment
- Linked relevant incidents from the further reading of modules 04, 05, 07, 10, 11, 13, 14, 16,
  17 and 18, and added the new studies to the further reading of modules 15 and 16

## 0.4.1 - 2026-08-27

- Added `docs/body-of-knowledge/togaf-alignment.md`, proposing how the six BoK knowledge
  areas relate to the TOGAF Architecture Development Method, positioned as complementary
  rather than competing, following the precedent of IT4IT, ArchiMate and the Digital
  Practitioner Body of Knowledge
- Linked the alignment document from the BoK README

## 0.4.0 - 2026-08-27

- Built out `regional-bank`, `manufacturing-company` and `public-sector-service` case studies
  to the same depth as Northstar and Healthcare Clinic (business context, constraints,
  stakeholders, current process, data inventory, event injects, sample dataset) — all five
  case studies are now complete standalone cases
- Added five worked examples (business case, opportunity matrix, architecture decision
  record, evaluation plan, risk register) for each of the four non-Northstar cases, so every
  case study now has a full set of solved deliverables under `examples/`
- Rewrote `examples/README.md` and `case-studies/README.md` to index the expanded set

## 0.3.0 - 2026-08-27

- Added the Open AI Consulting Body of Knowledge (`docs/body-of-knowledge/`): six knowledge
  areas covering AI Foundations, Problem Discovery and Opportunity Assessment, Engagement
  Design, Architecture and Solution Design, Evaluation and Economics, and Delivery and
  Sustainment, each with topic definitions, two-tier (Foundation/Practitioner) competency
  statements, common pitfalls, and a curriculum crosswalk
- Linked the Body of Knowledge from the root README and the course map

## 0.2.2 - 2026-08-02

- Named and structured the four-move opportunity assessment method (reframe, test fit, weigh,
  recommend) in module 07, referenced consistently across its README, exercise and
  facilitator guide
- Added suggested phrasing for common discovery-call moments to the Discovery Call Guide
  template

## 0.2.1 - 2026-08-01

- Added 12 templates that were referenced by exercises but did not previously exist
  (AI System Classification, LLM Interaction Patterns, Data Flow Notes, Permitted Use
  Statement, Scope and Assumptions, Knowledge and Context Design, AI Workflow
  Specification, Prototype README, Known Limitations, Reliability and Control Plan,
  Failure Mode Register, Training Outline)
- Linked the new templates from the corresponding module exercises
- Updated the templates index with two new categories (Classification, Prototype)

## 0.2.0 - 2026-08-01

- Rewrote lecture notes and facilitator guides across all 18 modules to remove
  duplicated boilerplate and add module-specific depth
- Added regulatory and agentic-tooling content (EU AI Act, GDPR, MCP) to relevant modules
- Added cross-links between exercises, templates, case studies and adjacent modules
- Added verified further-reading sources to all modules and the reading list
- Added a full healthcare-clinic case study to match the Northstar case in depth

## 0.1.0 - 2026-07-31

- Initial open curriculum structure
- Eighteen lecture packages
- Northstar running case
- Consulting templates
- Worked examples
- Vendor-neutral Python labs
- Contribution and governance documentation
