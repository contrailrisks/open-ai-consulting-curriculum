# Further Reading: Workflow and Agent Design

Use current, authoritative and primary sources where practical.

## Recommended sources

- **"Building Effective AI Agents" (Anthropic Engineering, 2024).** https://www.anthropic.com/engineering/building-effective-agents — draws the workflow-vs-agent distinction this module relies on and walks through named patterns (prompt chaining, routing, orchestrator-worker, evaluator-optimizer); a practitioner source with worked examples rather than academic rigour.
- **Model Context Protocol specification (Anthropic and contributors).** https://modelcontextprotocol.io/specification/2025-11-25 — the open standard for connecting models to tools, data and other agents; relevant to designing where deterministic code, tool calls and model decisions sit in a workflow. Now governed by a multi-vendor foundation, so check the current specification date before citing details.
- **"Writing Effective Tools for AI Agents" (Anthropic Engineering, 2025).** https://www.anthropic.com/engineering/writing-tools-for-agents — practical guidance on tool definition, naming and scoping, directly relevant to bounding agent responsibilities and reducing unnecessary complexity.
- **OWASP Top 10 for LLM Applications (2025 edition).** https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/ — includes "Excessive Agency" and "Improper Output Handling," both squarely about workflow and agent design boundaries; check for a newer edition before citing specific rankings.
- **Thoughtworks Technology Radar, Volume 33 (November 2025).** https://www.thoughtworks.com/about-us/news/2025/thoughtworks-tech-radar-33-rapid-ai — a practitioner-sourced snapshot of agentic system and protocol trends (including MCP adoption); useful for triangulating what is genuinely maturing versus hype, but it reflects one consultancy's client base and updates twice a year.

## Real-world cases

Documented incidents from the [real-world incidents casebook](../../references/real-world-incidents.md) that illustrate this module's failure modes:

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
