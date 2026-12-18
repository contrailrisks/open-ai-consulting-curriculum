# Further Reading: Reliability and Controls

Use current, authoritative and primary sources where practical.

## Recommended sources

- **"Reduce hallucinations" (Claude Docs, Anthropic).** https://docs.claude.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-hallucinations — official guidance on techniques (permission to abstain, quote grounding, citation, best-of-N checks) directly relevant to designing fallback and abstention behaviour; framed around Claude specifically, so treat the underlying principles as more portable than the exact prompts.
- **OWASP Top 10 for LLM Applications (2025 edition).** https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/ — a structured list of failure and abuse categories (prompt injection, excessive agency, unbounded consumption) that maps well onto the module's normal/edge/failure condition framing; check for a newer edition before citing rankings.
- **NIST AI 600-1, "Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile" (NIST, 2024).** https://www.nist.gov/itl/ai-risk-management-framework — a government catalogue of generative AI risks and over 400 mitigation actions; useful as a checklist when allocating control ownership across a design.
- **Claude API error handling and status code reference (Anthropic).** https://platform.claude.com/docs/en/api/errors — official documentation distinguishing retryable from non-retryable failures and idempotency concerns, relevant to designing input, output and escalation controls at the system boundary.
- **"Hidden Technical Debt in Machine Learning Systems" (D. Sculley et al., Google, NeurIPS 2015).** https://papers.neurips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems.pdf — a peer-reviewed paper on how ML systems accumulate hidden failure modes (entanglement, feedback loops, undeclared consumers); predates generative AI but the systemic-risk framing still applies directly to control design and ownership.

## Real-world cases

Documented incidents from the [real-world incidents casebook](../../references/real-world-incidents.md) that illustrate this module's failure modes:

- [Air Canada chatbot](../../references/real-world-incidents.md#air-canada-chatbot)
- [OpenClaw inbox deletion](../../references/real-world-incidents.md#openclaw-inbox-deletion)
- [OpenAI agent breach of Hugging Face](../../references/real-world-incidents.md#openai-agent-breach-of-hugging-face)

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
