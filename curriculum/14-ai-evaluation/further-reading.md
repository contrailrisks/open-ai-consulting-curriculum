# Further Reading: AI Evaluation

Use current, authoritative and primary sources where practical.

## Recommended sources

- **OpenAI Evals (openai/evals, GitHub).** https://github.com/openai/evals — an open-source framework and benchmark registry for evaluating LLMs and LLM-based systems; useful as a concrete example of combining deterministic checks with model-graded evaluation. OpenAI has since introduced a separate hosted evals product, so check whether the open-source repo or the hosted API is the better fit before building on it.
- **HELM (Holistic Evaluation of Language Models), Stanford Center for Research on Foundation Models.** https://github.com/stanford-crfm/helm — an academic, open-source framework for evaluating models across multiple metrics (not just accuracy), relevant to the module's point that "working" needs more than one dimension of measurement; the leaderboard focuses on comparing foundation models rather than bespoke business use cases, so treat it as a methodology reference rather than a template.
- **"Reduce hallucinations" (Claude Docs, Anthropic).** https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations — official guidance on grounding and verification techniques, relevant to building a representative evaluation dataset that actually tests for factual failure modes.
- **"Evaluating and Debugging Generative AI" (DeepLearning.AI, with Weights & Biases).** https://www.deeplearning.ai/short-courses/evaluating-debugging-generative-ai/ — a short practitioner course on systematically tracking and evaluating model iterations; useful for the module's emphasis on using evaluation results to guide iteration rather than as a one-off gate. Course content and tooling may change as the platform updates.
- **OWASP Top 10 for LLM Applications (2025 edition).** https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/ — useful as a checklist of failure categories an evaluation dataset should deliberately probe for (e.g. sensitive information disclosure, misinformation), not just the happy path; check for a newer edition before citing specific items.

## Real-world cases

Documented incidents from the [real-world incidents casebook](../../references/real-world-incidents.md) that illustrate this module's failure modes:

- [New York City MyCity chatbot](../../references/real-world-incidents.md#new-york-city-mycity-chatbot)
- [Name bias in resume screening](../../references/real-world-incidents.md#name-bias-in-resume-screening)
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
