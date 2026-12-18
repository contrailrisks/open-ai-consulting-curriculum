# Further Reading: Context and Knowledge Engineering

Use current, authoritative and primary sources where practical.

## Recommended sources

- **"Contextual Retrieval" (Anthropic, 2024).** Anthropic Engineering blog, https://www.anthropic.com/engineering/contextual-retrieval — a concrete, benchmarked technique (contextual embeddings plus contextual BM25) for reducing retrieval failures, directly relevant to chunking and retrieval design decisions in this module. Anthropic reports specific implementation details and limitations, which makes it a good example of "show your evidence" practitioner writing.
- **"Generative AI with RAG" reference architectures (Google Cloud Architecture Center).** https://docs.cloud.google.com/architecture/rag-reference-architectures — vendor documentation covering ingestion, chunking, indexing and retrieval component choices; useful as a checklist even outside Google Cloud, but treat it as one vendor's opinionated pattern rather than a neutral standard.
- **OWASP Top 10 for LLM Applications (2025 edition).** OWASP GenAI Security Project, https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/ — covers risks directly tied to context engineering, including sensitive information disclosure, vector/embedding weaknesses and data poisoning; check for a newer edition before citing specific item numbers.
- **NIST AI 600-1, "Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile" (NIST, 2024).** https://www.nist.gov/itl/ai-risk-management-framework — a government-produced catalogue of generative AI risks (including confabulation and data privacy) and mitigation actions; relevant to how source authority, provenance and staleness should be handled when designing an information environment.
- **Model Context Protocol specification (Anthropic and contributors).** https://modelcontextprotocol.io/ — the open specification for how models connect to external data and tools; relevant to how retrieval and knowledge sources are exposed to a model in a structured, permissioned way. The spec is still evolving, so check the version date.

## Real-world cases

Documented incidents from the [real-world incidents casebook](../../references/real-world-incidents.md) that illustrate this module's failure modes:

- [Cursor support bot](../../references/real-world-incidents.md#cursor-support-bot)
- [EchoLeak prompt injection](../../references/real-world-incidents.md#echoleak-prompt-injection)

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
