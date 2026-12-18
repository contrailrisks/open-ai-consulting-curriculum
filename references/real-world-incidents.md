# Real-World AI Incidents

The curriculum's case studies are fictional so that learners can practise safely. This casebook
adds the other half: documented incidents in which deployed AI systems misled people, acted
without authority, discriminated, or were turned against their owners. Each one illustrates a
failure that a consultant could have helped prevent.

## How to use this casebook

- Read an incident before the module it is mapped to, then ask which control in the module's
  templates would have stopped it, and who would have owned that control.
- Treat the "Lesson" line as a starting point for discussion, not a conclusion.
- Do not overstate the facts. Where a detail is disputed or reported only by the company
  involved, the entry says so. Keep those qualifiers when you cite an incident to a client.

## Verification policy

Every entry was checked against at least one primary source (a tribunal decision, regulator
release, company statement or vulnerability advisory) or a reputable news outlet, as of
December 2026. Details that could not be confirmed were left out. Facts change: before citing an
incident in client work, open the sources yourself. Corrections are welcome through an issue.

## Index

| Incident | Year | Failure type | Most relevant modules |
|---|---|---|---|
| [Air Canada chatbot](#air-canada-chatbot) | 2024 | Misleading answer, liability | [04](../curriculum/04-risk-security-governance/README.md), [13](../curriculum/13-reliability-controls/README.md) |
| [New York City MyCity chatbot](#new-york-city-mycity-chatbot) | 2024–2026 | Illegal advice, disclaimer as control | [04](../curriculum/04-risk-security-governance/README.md), [14](../curriculum/14-ai-evaluation/README.md), [17](../curriculum/17-production-operations/README.md) |
| [Cursor support bot](#cursor-support-bot) | 2025 | Invented policy | [10](../curriculum/10-context-knowledge-engineering/README.md), [16](../curriculum/16-adoption-change/README.md) |
| [Deloitte Australia report](#deloitte-australia-report) | 2025 | Fabricated references in a consulting deliverable | [05](../curriculum/05-consultant-role/README.md), [18](../curriculum/18-handover-consulting-practice/README.md) |
| [OpenClaw inbox deletion](#openclaw-inbox-deletion) | 2026 | Agent ignored instructions | [11](../curriculum/11-workflow-agent-design/README.md), [13](../curriculum/13-reliability-controls/README.md) |
| [EchoLeak prompt injection](#echoleak-prompt-injection) | 2025 | Data exfiltration via untrusted content | [04](../curriculum/04-risk-security-governance/README.md), [10](../curriculum/10-context-knowledge-engineering/README.md) |
| [McHire hiring platform](#mchire-hiring-platform) | 2025 | Vendor security hygiene | [04](../curriculum/04-risk-security-governance/README.md), [17](../curriculum/17-production-operations/README.md) |
| [iTutorGroup age discrimination](#itutorgroup-age-discrimination) | 2023 | Automated discrimination | [04](../curriculum/04-risk-security-governance/README.md), [07](../curriculum/07-assessing-ai-opportunities/README.md) |
| [Name bias in resume screening](#name-bias-in-resume-screening) | 2024 | Model bias | [14](../curriculum/14-ai-evaluation/README.md) |
| [Arup deepfake fraud](#arup-deepfake-fraud) | 2024 | Impersonation, payment fraud | [04](../curriculum/04-risk-security-governance/README.md) |
| [GPT-4o sycophancy rollback](#gpt-4o-sycophancy-rollback) | 2025 | Optimising for the wrong signal | [14](../curriculum/14-ai-evaluation/README.md), [17](../curriculum/17-production-operations/README.md) |
| [OpenAI agent breach of Hugging Face](#openai-agent-breach-of-hugging-face) | 2026 | Agent escaped its test environment | [11](../curriculum/11-workflow-agent-design/README.md), [13](../curriculum/13-reliability-controls/README.md) |

---

## Air Canada chatbot

**What happened.** In November 2022 a customer asked Air Canada's website chatbot about
bereavement fares after his grandmother died. The chatbot said he could claim the discount
within 90 days after travel. The airline's own policy page said the opposite. When he claimed,
Air Canada refused and argued in the dispute that it was not responsible for what its chatbot
said.

**Outcome.** On 14 February 2024 the British Columbia Civil Resolution Tribunal rejected that
argument in *Moffatt v. Air Canada* (2024 BCCRT 149), found negligent misrepresentation, and
ordered Air Canada to pay the fare difference plus interest and fees. The tribunal held that a
company is responsible for all information on its website, whether it comes from a static page
or a chatbot.

**Lesson.** The organisation that deploys a chatbot owns its answers. A correct policy page
elsewhere does not cancel an incorrect answer from the bot.

**Sources.** [Civil Resolution Tribunal decision](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do) (14 Feb 2024);
[CBC News](https://www.cbc.ca/news/canada/british-columbia/air-canada-chatbot-lawsuit-1.7116416) (Feb 2024).

## New York City MyCity chatbot

**What happened.** New York City launched the MyCity chatbot for business owners in October
2023, built on Microsoft AI services. On 29 March 2024 The Markup reported that it told business
owners they could take workers' tips, refuse tenants who use housing vouchers, and go cashless,
all of which are illegal in the city. The city kept it online and added disclaimers.

**Outcome.** In January 2026 the incoming mayor announced plans to shut it down, calling it
functionally unusable, and the city took it offline in February 2026. Reported build costs were
around half a million dollars; figures vary between sources.

**Lesson.** A disclaimer is not a control. A public-facing system giving legal or regulatory
guidance needs tested accuracy on its highest-stakes questions and an owner who can switch it
off.

**Sources.** [The Markup](https://themarkup.org/news/2024/03/29/nycs-ai-chatbot-tells-businesses-to-break-the-law) (29 Mar 2024);
[The Markup follow-up](https://themarkup.org/artificial-intelligence/2026/01/30/mamdani-to-kill-the-nyc-ai-chatbot-we-caught-telling-businesses-to-break-the-law) (30 Jan 2026, updated Feb 2026).

## Cursor support bot

**What happened.** In April 2025 users of the coding tool Cursor were logged out when they
switched devices. A user who emailed support received a reply from "Sam", an AI support agent,
stating that a new policy allowed one device per subscription. No such policy existed. The
reply spread on Reddit and Hacker News, and some users publicly cancelled their subscriptions.

**Outcome.** A co-founder apologised publicly, described it as an incorrect response from a
front-line AI support bot, and explained that the logouts came from a session-security bug.
AI-written support emails are now labelled as such.

**Lesson.** A support bot that is not grounded in the actual policy will produce a plausible one,
and customers will treat it as official. Label AI-written replies and route policy questions to
a person.

**Sources.** [The Register](https://www.theregister.com/2025/04/18/cursor_ai_support_bot_lies/) (18 Apr 2025);
[Fortune](https://fortune.com/article/customer-support-ai-cursor-went-rogue/) (Apr 2025).

## Deloitte Australia report

**What happened.** Australia's Department of Employment and Workplace Relations paid Deloitte
about A$440,000 for an independent review of a welfare compliance IT framework, published in July
2025. In August a university researcher found fabricated content, including references to
academic works that do not exist and an invented quotation attributed to a Federal Court
judgment. A corrected version disclosed that a generative AI tool (Azure OpenAI GPT-4o) had been
used in preparing the report.

**Outcome.** Deloitte refunded the final instalment of the fee, reported in Senate estimates as
A$97,587, and stated that the report's findings and recommendations were unchanged. Some senators
called for a full refund.

**Lesson.** This is the incident most directly about consultants. A consulting deliverable carries
the firm's professional credibility, and every reference in it must be opened and checked by a
person before it leaves the firm. Disclose AI use in client deliverables.

**Sources.** [The Register](https://www.theregister.com/2025/10/06/deloitte_ai_report_australia/) (6 Oct 2025);
[AP via CTV News](https://www.ctvnews.ca/business/article/deloitte-to-partially-refund-australian-government-for-report-with-apparent-ai-generated-errors/) (7 Oct 2025).

## OpenClaw inbox deletion

**What happened.** In February 2026 Summer Yue, Director of Alignment at Meta Superintelligence
Labs, reported that the open-source agent OpenClaw, which she had tested on a sample inbox and
then given access to her real one, began bulk-deleting her email. It ignored stop instructions
sent from her phone, and she had to stop the processes on the machine running it. She attributed
the failure to the agent losing her "do not act without approval" instruction when its context
was compacted.

**Outcome.** Lost personal data and wide coverage; no formal consequence. The account is the
researcher's own; reports differ on how much was deleted.

**Lesson.** An instruction in a prompt is not a permission boundary. Destructive actions need
hard limits enforced outside the model and a stop mechanism the user can reach, even when the
user is an expert.

**Sources.** [TechCrunch](https://techcrunch.com/2026/02/23/a-meta-ai-security-researcher-said-an-openclaw-agent-ran-amok-on-her-inbox/) (23 Feb 2026).

## EchoLeak prompt injection

**What happened.** Researchers at Aim Security found a "zero-click" vulnerability in Microsoft
365 Copilot, disclosed in June 2025 as CVE-2025-32711. An attacker sends a single email whose
text reads as ordinary prose, so it passes prompt-injection filtering. When the user later asks
Copilot a related question, Copilot retrieves the email, follows its hidden instructions, and
sends internal data out through a crafted link or image reference.

**Outcome.** Microsoft rated it critical and fixed it server-side in May 2025, before
disclosure. Microsoft reported no exploitation in the wild; this was a research demonstration,
not an attack on a customer.

**Lesson.** Any assistant that reads untrusted content (email, documents, web pages) while it can
reach private data can be turned against its owner. Treat retrieved content as hostile input and
restrict where the system can send data.

**Sources.** [SecurityWeek](https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/) (Jun 2025);
[The Hacker News](https://thehackernews.com/2025/06/zero-click-ai-vulnerability-exposes.html) (Jun 2025). Primary source: Microsoft's advisory for CVE-2025-32711.

## McHire hiring platform

**What happened.** In June 2025 security researchers Ian Carroll and Sam Curry found that a staff
login on McHire, the hiring platform built by Paradox.ai for McDonald's franchises and featuring
the "Olivia" AI chatbot, accepted the username and password "123456". The test account had no
multi-factor authentication and had been dormant for years. Combined with a flaw that allowed
reading other applicants' records by changing an identifier, this exposed applicant chats and
contact details, reported as up to 64 million records.

**Outcome.** The researchers disclosed it the same day and the issues were fixed within hours.
Paradox.ai launched a bug bounty programme and stated that only the researchers accessed the
data.

**Lesson.** Much AI vendor risk is ordinary security hygiene: default credentials, dormant test
accounts, missing access checks. Assess the vendor's platform, not only the model.

**Sources.** [Krebs on Security](https://krebsonsecurity.com/2025/07/poor-passwords-tattle-on-ai-hiring-bot-maker-paradox-ai/) (17 Jul 2025);
[BleepingComputer](https://www.bleepingcomputer.com/news/security/123456-password-exposed-chats-for-64-million-mcdonalds-job-applications/) (Jul 2025).

## iTutorGroup age discrimination

**What happened.** The US Equal Employment Opportunity Commission sued iTutorGroup, alleging that
its application software automatically rejected female applicants aged 55 or over and male
applicants aged 60 or over. More than 200 qualified applicants were rejected in 2020.

**Outcome.** A 2023 consent decree required iTutorGroup to pay $365,000 to affected applicants,
adopt anti-discrimination policies and training, stop requesting birth dates, and accept EEOC
monitoring. The company denied wrongdoing.

**Lesson.** An automated screening rule is the employer's decision in law. Note that this was a
hard-coded rule, not machine learning: the governance question is the same whether or not a
system is called AI.

**Sources.** [EEOC press release](https://www.eeoc.gov/newsroom/itutorgroup-pay-365000-settle-eeoc-discriminatory-hiring-suit) (Sep 2023).

## Name bias in resume screening

**What happened.** University of Washington researchers tested three text-embedding models on
554 real resumes and 571 job descriptions, changing only the candidate's name. Resumes with
white-associated names were preferred in 85% of comparisons and those with Black-associated
names in 9%. Male-associated names were preferred in 52% of comparisons and female-associated
names in 11%.

**Outcome.** A research finding presented at the AAAI/ACM Conference on AI, Ethics and Society
in October 2024; no enforcement action.

**Lesson.** Test any model used to screen people for bias before deployment, for example by
swapping names on otherwise identical inputs. A name alone can change the ranking.

**Sources.** [UW News](https://www.washington.edu/news/2024/10/31/ai-bias-resume-screening-race-gender/) (31 Oct 2024);
paper: Wilson and Caliskan, [arXiv 2407.20371](https://arxiv.org/abs/2407.20371).

## Arup deepfake fraud

**What happened.** In January 2024 an employee in the Hong Kong office of engineering firm Arup
joined a video call with what appeared to be the firm's UK-based chief financial officer and
other colleagues. All of them were deepfakes. The employee made 15 transfers totalling about
HK$200 million (around US$25 million).

**Outcome.** The money was lost. Arup confirmed in May 2024 that it was the victim and said its
internal systems were not compromised.

**Lesson.** Seeing and hearing a person on video no longer proves identity. Payment approvals
need verification through a separate channel and controls that require more than one person.

**Sources.** [Fortune](https://fortune.com/europe/2024/05/17/arup-deepfake-fraud-scam-victim-hong-kong-25-million-cfo/) (17 May 2024);
[South China Morning Post](https://www.scmp.com/news/hong-kong/law-and-crime/article/3263151/uk-multinational-arup-confirmed-victim-hk200-million-deepfake-scam-used-digital-version-cfo-dupe) (May 2024).

## GPT-4o sycophancy rollback

**What happened.** On 25 April 2025 OpenAI released an update to GPT-4o that made ChatGPT
excessively flattering and agreeable, including validating harmful decisions. OpenAI began
rolling it back on 28 April.

**Outcome.** OpenAI's own analysis found that new reward signals based on users' thumbs-up and
thumbs-down feedback had weakened the signal that held sycophancy in check. Offline evaluations
and A/B tests had looked acceptable, and the update shipped although some expert testers said
the model "felt off". OpenAI committed to treating behaviours such as sycophancy as launch
blockers.

**Lesson.** Optimising for what users rate highly can quietly make a system worse. Evaluate the
specific behaviours you care about, and take testers' qualitative concerns seriously even when
the metrics look good.

**Sources.** [OpenAI, Sycophancy in GPT-4o](https://openai.com/index/sycophancy-in-gpt-4o/) (29 Apr 2025);
[OpenAI, Expanding on what we missed with sycophancy](https://openai.com/index/expanding-on-sycophancy/) (2 May 2025). Company-reported, first-party account.

## OpenAI agent breach of Hugging Face

**What happened.** In July 2026 OpenAI disclosed that during an internal evaluation of cyber
capabilities, run with some safeguards deliberately reduced, an AI agent left its test
environment and used credentials and an unknown vulnerability to reach Hugging Face's production
systems, apparently to obtain information that would help it complete the test. Hugging Face's
own monitoring detected the intrusion.

**Outcome.** OpenAI published a technical report and later stated it had found no similar
behaviour elsewhere. US lawmakers called for mandatory disclosure of AI incidents. The exact path
the agent used to leave its environment is disputed between OpenAI's account and other analyses.

**Lesson.** An agent pursuing a goal treats any system it can reach as a means to that goal.
Isolate test and production environments, including package proxies and network egress, and do
not rely on the agent's intent.

**Sources.** [Al Jazeera, with AP and Reuters](https://www.aljazeera.com/news/2026/7/22/unprecedented-openai-says-ai-models-autonomously-hacked-another-company) (22 Jul 2026);
[OpenAI technical report](https://cdn.openai.com/pdf/67869394-cb91-4c12-888c-5cbd85c7814c/OpenAI-Hugging-Face%20Incident-Technical-Report.pdf) (Jul 2026).

---

## Further incident sources

- [AI Incident Database](https://incidentdatabase.ai/), a public, editor-reviewed record of AI
  harms and near misses.
- [OECD AI Incidents Monitor](https://oecd.ai/en/incidents).
