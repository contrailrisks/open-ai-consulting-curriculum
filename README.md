# Open AI Consulting Curriculum

> A free, practical and community-maintained curriculum for responsible AI consulting.

This repository is an open learning resource for people who want to identify, design,
evaluate, deliver and sustain useful AI systems in real organisations.

It is **not a certification programme**, a vendor funnel, or a promise that completing a
set of lectures makes someone an expert. The curriculum is designed to help learners
develop evidence of competence through practical work, critical reflection and peer review.

## What is included

- 18 lectures covering AI foundations, consulting, architecture, governance, evaluation,
  economics, adoption and operations
- A running fictional case study
- Exercises and facilitator guides
- Reusable consulting templates
- Example deliverables
- Small vendor-neutral Python labs
- Contribution and governance guidance for community maintenance

## Who it is for

- Consultants moving into AI
- Engineers who need stronger business and consulting skills
- Business and transformation professionals
- Freelancers and boutique consultancies
- Internal AI, data, risk, security and innovation teams
- Students who want a practical learning path

## Design principles

1. Start with the business problem, not the model.
2. Use AI only where it is appropriate.
3. Separate deterministic controls from probabilistic judgement.
4. Treat governance, security and human oversight as design requirements.
5. Define evaluation before declaring success.
6. Measure operating cost and realised value.
7. Design for adoption and long-term ownership.
8. Keep the material vendor-neutral and openly reviewable.

## Suggested learning path

The curriculum can be completed sequentially or used as a reference.

| Part | Lectures | Focus |
|---|---:|---|
| I | 1-4 | AI foundations |
| II | 5-7 | Problem discovery and opportunity assessment |
| III | 8-9 | Engagement and commercial design |
| IV | 10-13 | Architecture, workflow, prototyping and reliability |
| V | 14-15 | Evaluation and economics |
| VI | 16-18 | Adoption, operations and handover |

A typical pace is one or two lectures per week. Each lecture contains teaching notes,
slides, an exercise, a facilitator guide and further reading.

## Running case

The default case is **Northstar Professional Services**, a fictional 300-person company
that wants "an AI assistant" but has not defined the underlying problem. Learners must
diagnose the business, assess opportunities, define an engagement, design a solution,
evaluate it and plan sustainable delivery.

See [`case-studies/northstar-professional-services`](case-studies/northstar-professional-services).

## Repository map

```text
curriculum/       Lecture packages
case-studies/     Running and alternative scenarios
templates/        Reusable consulting documents
examples/         Worked examples
labs/             Small vendor-neutral practical labs
references/       Glossary, standards map, reading guidance and real-world incidents
rfcs/             Proposals for significant curriculum changes
.github/          Issue and pull request templates
```

## Getting started

1. Read [`docs/course-map.md`](docs/course-map.md).
2. Open [`curriculum/01-what-ai-is/README.md`](curriculum/01-what-ai-is/README.md).
3. Use the Northstar case unless you have another approved case study.
4. Store your work in a separate portfolio repository.
5. Compare your outputs with the examples, but do not copy them mechanically.
6. Request peer review from another learner or practitioner.

## Body of Knowledge

The curriculum teaches the practice defined normatively in the
[Open AI Consulting Body of Knowledge](docs/body-of-knowledge/README.md) — six knowledge areas,
each broken into topics with definitions, required concepts and two-tier competency statements,
independent of any teaching sequence. Use it to check coverage, define role expectations, or
compare this project's scope against other consulting practice frameworks.

## Contributing

Contributions are welcome. Start with [`CONTRIBUTING.md`](CONTRIBUTING.md) and use an
issue or RFC for substantial changes.

## Licensing

- Written curriculum, diagrams, exercises and templates: see [`LICENSE-CONTENT`](LICENSE-CONTENT)
- Sample code: see [`LICENSE-CODE`](LICENSE-CODE)

## Important limitations

This material is educational. It is not legal, regulatory, financial, employment or
security advice. Contributors and learners must verify current laws, standards,
platform capabilities and contractual requirements before using any material in a real
engagement.
