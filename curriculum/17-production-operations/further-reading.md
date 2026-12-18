# Further Reading: Production Operations

Use current, authoritative and primary sources where practical.

## Recommended sources

- **Site Reliability Engineering: How Google Runs Production Systems, edited by Betsy Beyer, Chris Jones, Jennifer Petoff and Niall Richard Murphy (O'Reilly / Google, freely available at sre.google).** https://sre.google/books/ — the foundational text on monitoring, incident response, on-call and change management for production systems; not AI-specific, so apply the operational discipline (SLOs, error budgets, postmortems) to an AI system's own failure modes rather than expecting AI-specific content.
- **"Reduce hallucinations" (Claude Docs, Anthropic).** https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations — relevant to defining what to monitor for in production, since hallucination and grounding failures are a production risk category distinct from traditional software bugs.
- **OWASP Top 10 for LLM Applications (2025 edition).** https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/ — a checklist of AI-specific production risks (unbounded consumption, supply chain, sensitive information disclosure) relevant to building a production-readiness checklist and incident taxonomy; check for a newer edition before citing rankings.
- **"Hidden Technical Debt in Machine Learning Systems" (D. Sculley et al., Google, NeurIPS 2015).** https://papers.neurips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems.pdf — a peer-reviewed paper on why ML systems accumulate maintenance burden differently from traditional software (data dependencies, feedback loops, configuration debt); directly relevant to planning for model, prompt, data and vendor change over time.
- **"Rules of Machine Learning: Best Practices for ML Engineering" (Martin Zinkevich, Google).** https://martin.zinkevich.org/rules_of_ml/rules_of_ml.pdf — later sections cover monitoring, staleness and slow feedback loops in production ML systems; predates generative AI, so read for the operational principles rather than the specific tooling.

## Real-world cases

Documented incidents from the [real-world incidents casebook](../../references/real-world-incidents.md) that illustrate this module's failure modes:

- [New York City MyCity chatbot](../../references/real-world-incidents.md#new-york-city-mycity-chatbot)
- [McHire hiring platform](../../references/real-world-incidents.md#mchire-hiring-platform)
- [GPT-4o sycophancy rollback](../../references/real-world-incidents.md#gpt-4o-sycophancy-rollback)

## Suggested source types

- Official model and platform documentation
- Peer-reviewed research
- Government or regulator guidance
- Recognised standards bodies
- Security and safety research organisations
- Practitioner case studies with transparent methods
- Independent evaluations

## Reading questions

- What assumptions does the source make?
- Is the evidence experimental, observational or anecdotal?
- Does the source describe limitations?
- Could the guidance have changed since publication?
- Is the source selling a product or service?
- Does the recommendation apply to the Northstar context?

## Contribution note

Add references through a pull request. Include title, author or organisation, publication
date, link, why it is relevant and any important limitation. Verify current editions before
citing standards, laws or platform features.
