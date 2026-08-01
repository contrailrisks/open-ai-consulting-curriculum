# Further Reading: Building a Useful Prototype

Use current, authoritative and primary sources where practical.

## Recommended sources

- **"Structured model outputs" (OpenAI API documentation).** https://developers.openai.com/api/docs/guides/structured-outputs — official documentation on constraining model output to a JSON schema, directly relevant to the module's guidance on structured output and validation; check which models and API surfaces (Chat Completions, Responses) support it before relying on specifics.
- **"12-Factor Agents" (Dex Horthy / HumanLayer, GitHub).** https://github.com/humanlayer/12-factor-agents — a widely circulated, practitioner-written checklist of principles (own your prompts, own your control flow, treat tool calls as structured data) for moving an LLM prototype toward something reliable; it is an opinionated community resource rather than a vendor standard, so treat it as a discussion prompt rather than a spec.
- **Claude API error handling documentation (Anthropic).** https://platform.claude.com/docs/en/api/errors — official reference on error types, retry behaviour and idempotency; relevant to the module's emphasis on error handling as part of a minimal but honest prototype architecture.
- **"Rules of Machine Learning: Best Practices for ML Engineering" (Martin Zinkevich, Google).** https://martin.zinkevich.org/rules_of_ml/rules_of_ml.pdf — an older but still widely cited internal-practice document; its early rules ("don't be afraid to launch without machine learning," "keep the first model simple") are directly applicable to scoping a narrow, testable prototype. Written before the LLM era, so apply the general engineering discipline rather than the ML-specific tooling advice.
- **"Building Effective AI Agents" (Anthropic Engineering, 2024).** https://www.anthropic.com/engineering/building-effective-agents — useful here specifically for its warning against unnecessary complexity and its advice to start with the simplest architecture that could plausibly work, which is the core prototyping discipline this module teaches.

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
