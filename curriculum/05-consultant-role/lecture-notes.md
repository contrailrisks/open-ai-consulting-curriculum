# Lecture Notes: The AI Consultant's Role

## Introduction

Teach problem-led consulting and disciplined diagnosis.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Roles and boundaries

Consulting can include diagnosis, design, implementation oversight, assurance and capability transfer, and these are meaningfully different jobs. Diagnosis produces a defined problem and options; design produces an architecture and a plan; implementation oversight tracks delivery against that plan without necessarily writing the code; assurance independently checks that a system meets its stated requirements, often after another party built it; capability transfer leaves the client able to run and improve the system without the consultant. A consultant who is vague about which of these they are doing tends to drift into all of them informally, which is how scope creep happens and how accountability becomes unclear when something goes wrong. The engagement should state, in writing, what the consultant owns and does not own — and that written boundary, not the consultant's good intentions, is what protects both sides when a dispute arises later.

## Problem before solution

Clients often request a chatbot, agent or copilot before defining the process problem. This is not usually because they are careless; it is because the technology is visible and the underlying process problem is not — nobody in an executive meeting says "our document taxonomy is inconsistent," but everyone has heard of AI assistants. The consultant's first responsibility is to understand the underlying need, which usually means declining to accept the client's named solution as the starting brief and instead asking what outcome the solution is meant to produce, and how that outcome is currently measured, if at all. This can be an uncomfortable conversation, particularly when the client has already announced the solution internally or to a board — part of professional judgement is knowing how to have that conversation without appearing obstructive.

## Discovery questions

Useful questions explore frequency (how often does this happen), volume (at what scale), delay (how long does it currently take), error (how often does it go wrong, and how is that detected), impact (what happens when it goes wrong), users (who does this work and who is affected by it), exceptions (what are the edge cases that do not fit the standard flow), data (what evidence exists versus what is assumed) and existing workarounds (what informal fixes have people already built around the official process). A consultant who asks only "what do you want the AI to do" will get an answer shaped by whatever technology the client has already imagined, rather than an answer that reveals the actual constraint. Sequencing matters: asking about frequency and volume before asking about desired features keeps the conversation anchored to evidence rather than aspiration.

## Evidence and assumptions

Consultants should separate observed facts (verified, ideally with a source or a measurement), stakeholder beliefs (what someone confidently asserts, which may or may not be accurate), and untested assumptions (gaps the consultant or client has filled in without evidence) — and should label each one differently in working documents rather than letting them blend into a single narrative. This discipline matters because stakeholder beliefs are frequently wrong in specific, costly ways: a sponsor may believe a process takes "about an hour" when it actually varies from twenty minutes to half a day depending on an exception nobody mentioned. Treating a belief as a fact early in an engagement can lock in a wrong scope that is expensive to unwind later.

## Professional judgement

Credibility includes saying no, recommending a simpler option and identifying where specialist support is required. Paradoxically, these are often the moments that build trust rather than damage it: a client who has heard a vendor promise everything is often more convinced by a consultant who says "this part is straightforward, but that part needs a specialist in data governance, and I am not that person" than by one who claims full competence across every domain. Saying no well requires a reason the client can act on — not "this is risky" in the abstract, but "this specific control is missing, and here is what closing that gap would take."

## Applying the ideas to Northstar

Northstar's engagement opens with a request — "introduce AI," originally suggested as "an internal chatbot" — that is a solution, not a problem statement, and the case explicitly notes that "the company has not yet defined the problem, success criteria or operating model." Applying this module means treating that opening request as the first thing to set aside, not the brief to execute.

Discovery questions map directly onto the case pack's evidence. Frequency and volume are partly answered by the process description (search alone takes "between 30 minutes and several hours"); error and impact are evidenced by the reported pain points (proposals sent with references to previous clients that should have been removed, reviewers "repeatedly correct the same wording"); exceptions and workarounds are visible in the note that "reuse of previous content is informal" and that different business units maintain separate templates outside any central process. A learner practising discovery on Northstar should be able to point to a specific line in current-process.md or data-inventory.md for each answer, rather than inferring plausible-sounding numbers.

Evidence-versus-assumption discipline is directly testable against the stakeholder list. The CEO "believes competitors are moving faster" — that is a belief, not an observed fact, and should not by itself justify a design decision. The Finance Director "does not accept assumed time savings as cash savings" — which is, in effect, that stakeholder enforcing exactly the evidence discipline this module teaches, and a consultant who has internalised this module should treat the Finance Director as an ally in scoping rigorously rather than an obstacle to convince.

Professional judgement is tested most sharply by the roles-and-boundaries question: a consultant engaged to "introduce AI" for proposal writing needs to be explicit about whether they own the process redesign, the data governance work implied by the data inventory's gaps, or only the technical build — because those are different engagements requiring different expertise, and Northstar's stated constraint that "no business unit has agreed to own model evaluation after the pilot" is exactly the kind of gap a consultant should name rather than quietly absorb.

## Questions for reflection

- What is the actual outcome Northstar's leadership wants, as distinct from the solution ("an AI assistant") they have already named?
- Which discovery question from this module would you ask first at Northstar, and what specific evidence in the case pack would you use to answer it?
- Which statements from Northstar's stakeholders are observed facts, which are beliefs, and which are untested assumptions — and how would you find out?
- Where would you draw the boundary of your own engagement (diagnosis, design, implementation oversight, assurance, capability transfer), and what would you explicitly decline to own?
- What is one thing you would tell the CEO "no" to, and what evidence would you offer instead?

## Common misconceptions

- Consultants must accept the client's proposed solution.
- More technical language creates credibility.
- Every discovery call should end with a sale.

## Summary

A consultant's core discipline is refusing to accept a client's named solution as the problem statement, and instead using structured discovery questions to separate observed facts from stakeholder belief and untested assumption. Roles and boundaries need to be explicit in writing, because vague scope is how accountability disappears when something goes wrong. Professional judgement — including the willingness to say no and to name where specialist help is needed — is what earns durable trust, more reliably than technical fluency alone.
