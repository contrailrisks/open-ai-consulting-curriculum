# Books, Papers and Courses

This list is intentionally curated by principle rather than popularity.

Add material that improves understanding of:

- Machine learning and generative AI foundations
- Human-computer interaction
- Systems thinking
- Consulting and problem framing
- Business process management
- Software architecture
- AI evaluation
- Security and threat modelling
- Privacy engineering
- Economics and benefits realisation
- Organisational change
- Professional ethics

Every addition should explain why it is useful and what limitation or bias the learner
should keep in mind.

## Curated list

A starting set of verified, real sources spanning the curriculum. This is a starting point,
not a complete syllabus — add to it through a pull request following the principle above.

### AI fundamentals and economics

- **Prediction Machines: The Simple Economics of Artificial Intelligence** by Ajay Agrawal,
  Joshua Gans and Avi Goldfarb (Harvard Business Review Press; updated and expanded edition).
  https://www.predictionmachines.ai/ — frames AI as a drop in the cost of prediction and applies
  standard economics to it, useful for building disciplined business cases rather than
  hype-driven ones. Read the updated and expanded edition, which accounts for generative AI.
- **AI Snake Oil: What Artificial Intelligence Can Do, What It Can't, and How to Tell the
  Difference** by Arvind Narayanan and Sayash Kapoor (Princeton University Press, 2024).
  A skeptical, evidence-based counterweight to vendor and media claims, useful for separating
  predictive AI from generative AI and for calibrating what is genuinely new. Written by
  academics with no AI vendor affiliation, but its examples will age as products change.
- **AI for Everyone**, Andrew Ng / DeepLearning.AI (Coursera). No-code introduction to what AI
  can and cannot do, aimed at non-technical stakeholders; useful as a shared-language starting
  point for client teams before deeper technical modules. Free to audit; course content is
  updated periodically, so check the syllabus date.

### Consulting practice and problem framing

- **The Trusted Advisor** by David H. Maister, Charles H. Green and Robert M. Galford (Simon &
  Schuster; 20th anniversary edition, 2021). A consulting classic on the trust equation and
  durable advisor-client relationships; relevant across engagement scoping, delivery and
  handover. Check you are reading the anniversary edition, which updates the original 2000 text.
- **Thinking in Systems: A Primer** by Donella H. Meadows, edited by Diana Wright (Chelsea
  Green Publishing, 2008). A short, non-technical introduction to systems thinking — stocks,
  flows, feedback loops, leverage points — useful for business process discovery and for
  reasoning about second-order effects of introducing AI into a workflow.
- **IMC USA Enforceable Code of Ethics**, Institute of Management Consultants USA.
  https://www.imcusa.org/about/ethics/code-of-ethics/ — a professional body's code on scope
  honesty, competence and conflicts of interest; relevant to engagement framing and to the
  handover module. US-specific; check for an equivalent local body where relevant.

### AI governance and risk

- **NIST AI 600-1: Artificial Intelligence Risk Management Framework — Generative Artificial
  Intelligence Profile** (National Institute of Standards and Technology, 2024).
  https://www.nist.gov/itl/ai-risk-management-framework — a government-produced catalogue of
  generative AI risks and mitigation actions, useful as a structured checklist across scoping,
  reliability design and handover. Companion to the broader 2023 AI RMF; check for updates.
- **OWASP Top 10 for Large Language Model Applications** (OWASP GenAI Security Project, 2025
  edition). https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/ — the most
  widely referenced practitioner list of LLM-specific security and safety risks. Updated
  periodically; verify you are citing the current edition and item numbering.
- **EU Artificial Intelligence Act**, Regulation (EU) 2024/1689 (European Union, in force from
  August 2024). https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai —
  the first comprehensive AI-specific regulation with extraterritorial reach; relevant wherever
  a client operates in or sells into the EU. Confirm applicability to the client's jurisdiction
  and check for amendments before citing specific articles.
- **Human Compatible: Artificial Intelligence and the Problem of Control** by Stuart Russell
  (Viking, 2019). A computer scientist's argument for why AI control and alignment matter even
  short of speculative future scenarios; useful background for risk and governance discussions.
  Written before the current generation of large language models, so treat the technical
  examples as dated even though the framing holds up.
- **Weapons of Math Destruction: How Big Data Increases Inequality and Threatens Democracy** by
  Cathy O'Neil (Crown, 2016). A widely cited, accessible account of how automated decision
  systems can encode and scale bias; relevant to risk, fairness and governance discussions.
  Predates generative AI and focuses mainly on predictive/scoring models, so use it for the
  underlying pattern rather than direct generative AI examples.

### Evaluation

- **OpenAI Evals** (openai/evals, GitHub). https://github.com/openai/evals — an open-source
  framework and benchmark registry for evaluating LLMs and LLM-based systems; a concrete
  reference for combining deterministic and model-graded evaluation. OpenAI has since added a
  separate hosted evals product, so check which is the better fit for a given use case.
- **HELM (Holistic Evaluation of Language Models)**, Stanford Center for Research on Foundation
  Models. https://github.com/stanford-crfm/helm — an academic, open-source framework for
  evaluating models across multiple metrics, not just accuracy; useful methodology reference
  even though its leaderboard compares foundation models rather than bespoke business use cases.
- **Evaluating and Debugging Generative AI**, DeepLearning.AI with Weights & Biases (short
  course). https://www.deeplearning.ai/short-courses/evaluating-debugging-generative-ai/ —
  practitioner-level introduction to systematic evaluation and iteration during development.
  Course content and tooling may change as the platform updates.

### Economics, business case and organisational change

- **The State of AI in 2025: Agents, Innovation, and Transformation**, McKinsey & Company.
  https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai — survey data
  on the gap between AI adoption and measured business impact, useful for calibrating a
  realistic business case. McKinsey has a commercial interest in AI advisory work.
- **AI at Work 2025: Momentum Builds, but Gaps Remain**, Boston Consulting Group.
  https://www.bcg.com/publications/2025/ai-at-work-momentum-builds-but-gaps-remain — survey of
  over 10,000 workers on training, leadership support and trust as adoption drivers; same
  commercial-interest caveat as the McKinsey report above.
- **The Prosci ADKAR Model**, Prosci. https://www.prosci.com/methodology/adkar — a widely used
  model (Awareness, Desire, Knowledge, Ability, Reinforcement) for individual-level change,
  relevant to treating adoption as a designed process. Prosci sells training and certification
  around this model; read the free overview critically.
- **Site Reliability Engineering: How Google Runs Production Systems**, edited by Betsy Beyer,
  Chris Jones, Jennifer Petoff and Niall Richard Murphy (O'Reilly / Google, freely available at
  sre.google). https://sre.google/books/ — the foundational text on operating production
  systems reliably (SLOs, error budgets, incident response); not AI-specific, so apply the
  operational discipline to an AI system's own failure modes.
