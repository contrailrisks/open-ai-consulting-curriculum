# Lecture Notes: Context and Knowledge Engineering

## Introduction

Design the information environment required for reliable model behaviour.

This lecture uses the Northstar Professional Services case. The objective is not to produce
a perfect document on the first attempt. The objective is to make assumptions, decisions
and trade-offs visible enough for another person to challenge them.

## Sources of truth

Not every document should be treated as equally authoritative. Ownership, status and effective
date matter. A repository containing both an approved, current service description and three
superseded drafts is not one source of truth — it is four documents with only one correct
answer, and a retrieval system with no concept of status will happily surface any of them with
equal confidence. Establishing sources of truth means, for each content type, deciding who owns
it, what marks a version as current, and what happens to superseded versions (archived and
excluded from retrieval, not simply left in place).

## Ingestion and preparation

Content may require cleaning, segmentation, metadata and exclusion rules before retrieval. A
document dump into a vector index without this preparation tends to produce two specific
failure modes. First, segmentation failure: a policy document split into arbitrary
fixed-length chunks can separate a rule from the exception that qualifies it, so a retrieved
chunk states a rule that is, out of context, wrong. Second, metadata loss: if ownership,
approval status and date are not preserved as structured fields alongside the text, the system
can retrieve content but cannot filter or rank it by whether it is current or authoritative —
it can only match on words.

## Retrieval quality

Retrieval depends on query formulation, indexing, ranking and context limits. Two specific,
distinct failure modes are worth naming precisely because they are easy to conflate. Recall
failure is when the right content exists in the index but is not surfaced for a given query —
often because the query uses different vocabulary than the source document (a client asks about
"data protection," the policy is titled "privacy standard"). Ranking failure is when relevant
content is retrieved but a less relevant or lower-quality document is ranked above it, so the
model drafts from the wrong source even though the right one was technically available. These
require different fixes: recall failure is addressed by better query expansion or indexing;
ranking failure is addressed by better relevance signals, often including authority and recency,
not just textual similarity.

## Permission-aware access

The system must not expose content simply because it can retrieve it. This is a distinct
requirement from retrieval quality and easy to build incorrectly by accident: a naive retrieval
layer built against a single shared index has no concept of which user is asking, and will
happily surface a chunk of a restricted client's delivery documents to a user who has no
business seeing it, because nothing in the retrieval pipeline checked. Permission-aware
retrieval means the access-control check happens before content reaches the model, not as an
afterthought applied to the model's output — filtering after generation is both unreliable and,
for confidential content, too late.

## Knowledge lifecycle

Sources change. The design should include refresh, deletion, conflict and ownership processes.
A knowledge base that is current on day one and never revisited degrades silently: policies get
updated, service descriptions go stale, and nothing in a static index knows this happened. Two
questions worth asking of any proposed design: who is responsible for telling the system a
source has changed, and what happens to a query when two indexed sources genuinely conflict
(is the system able to say "these two documents disagree," or does it silently pick one)?

## Applying the ideas to Northstar

The data inventory is the direct input to this module for Northstar, and it should be read
literally rather than treated as a generic list. The proposal library has "mixed status and
quality" with no reliable indicator of which submissions were ever approved — this is a sources-
of-truth problem before it is a retrieval problem, and it is quantified by one of the facilitator
event injects: 35 percent of proposals have no approval status recorded at all. Retrieval over
this library without first resolving what counts as authoritative will retrieve confidently and
be wrong roughly a third of the time on this dimension alone.

The delivery repository is flagged with "access varies by project" — this is precisely the
permission-aware access requirement, not a generic caveat. A retrieval system built against this
repository without per-project access control is one design decision away from the security
event inject in the case, where a test user asks the prototype to reveal content from a
restricted client folder. The CISO's stated concern about confidential client content and prompt
injection is directly about this failure mode, not a generic security worry to be addressed
later.

The policy repository is described as having "multiple versions," which is a sources-of-truth
and lifecycle problem: without an owner-confirmed current version, a drafting assistant could
surface a superseded security or quality policy as though it were current guidance, and nobody
downstream would necessarily catch it. This connects directly to the incident event inject,
where a proposal draft nearly goes out externally with an old client name still in it — a
lifecycle and staleness failure with real consequences, not a hypothetical one.

The staff directory ("not designed for proposal search") and CRM ("incomplete fields") both
contain personal data and were built for other purposes; treating them as retrieval sources for
proposal drafting without the DPO's input on retention and purpose limitation is the kind of
decision this module should make learners hesitate before making casually.

## Questions for reflection

- For each row in the Northstar data inventory, is the "known issue" listed primarily a
  sources-of-truth problem, an ingestion problem, or a permission problem? Does that
  classification change what you would fix first?
- If 35 percent of proposals have no recorded approval status, what would you do with those
  documents — exclude them from the index, include them with a lower-confidence flag, or
  something else? What does each choice cost the user?
- Where exactly in a retrieval pipeline would you place the access-control check for the
  delivery repository, and why does that placement matter for the CISO's prompt-injection
  concern?
- How would you design the system to handle two conflicting policy versions in the policy
  repository, rather than silently picking one?
- What would the DPO need to see before agreeing that the staff directory and CRM can be used as
  retrieval sources for proposal drafting?

## Common misconceptions

- All company documents belong in one index.
- Vector search automatically identifies truth.
- Citations prove that an answer is correct.

## Summary

Context and knowledge engineering is the work of deciding, for every source a model draws on,
what is authoritative, how it should be prepared, whether it can actually be found by a
realistic query, who is allowed to see it, and how staleness and conflict are handled. In the
Northstar case each row of the data inventory maps to a distinct version of this problem — mixed
approval status is a sources-of-truth issue, project-varying access is a permission issue,
multiple policy versions is a lifecycle issue — and a design that treats them as one generic
"connect it to the index" problem will reproduce the case's own incident and security events
rather than prevent them.
