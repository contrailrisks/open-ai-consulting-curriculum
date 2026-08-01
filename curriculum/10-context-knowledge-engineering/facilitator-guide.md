# Facilitator Guide: Context and Knowledge Engineering

## Session goal

Design the information environment required for reliable model behaviour.

## Suggested agenda

| Segment | Time |
|---|---:|
| Opening scenario and objectives | 10 minutes |
| Core concepts | 35 minutes |
| Guided example | 20 minutes |
| Break | 10 minutes |
| Group exercise | 45 minutes |
| Peer challenge | 20 minutes |
| Debrief and next steps | 15 minutes |

## Opening prompt

Ask learners to describe a situation where a technology solution was proposed before the
business problem was understood.

## Facilitation guidance

Push groups past "index everything" as fast as possible — it is the default first instinct and
it is wrong for this case specifically, because the data inventory contains at least three
sources (delivery repository, staff directory, CRM) with access or personal-data constraints
that make naive indexing actively harmful, not just imprecise. Ask each group to point at one
row of the data inventory and explain, specifically, what would go wrong if they indexed it
without preparation.

Distinguish recall failure from ranking failure explicitly if groups conflate them, which they
usually will on first attempt — ask "was the right document not in the index, or was it in the
index but buried under something worse?" These have different fixes and groups that can't tell
the difference haven't understood the mechanism, only the symptom.

The security event inject (a test user asking the prototype to reveal restricted client content)
is the single best diagnostic for this module. If you introduce it, ask groups to trace exactly
where in their design the access check would have caught it — "before retrieval" is the correct
answer; "we'd review the output before sending" is a weaker, after-the-fact answer that the CISO
in this case would not accept for a document containing confidential client content.

Watch for groups that treat citations as proof of correctness — a model that cites a superseded
policy document is still wrong, just wrong with a footnote. This is one of the module's named
misconceptions and worth calling out explicitly if it appears.

## Common misconceptions to challenge

- All company documents belong in one index.
- Vector search automatically identifies truth.
- Citations prove that an answer is correct.

## Debrief questions

- Pick one row of the Northstar data inventory. What specifically would you need to do to it
  before it's safe to retrieve from? A strong answer names a concrete step (access filtering,
  status metadata, exclusion of unapproved content); a weak answer says "clean the data" without
  specifying what "clean" means for that source.
- Where does your design place the access-control check relative to retrieval, and would it have
  stopped the security event inject if it had occurred during your pilot?
- What happens in your design when the policy repository's multiple versions genuinely
  contradict each other? Does the system surface the conflict or silently resolve it?
- If 35 percent of proposals have no approval status, what did your group decide to do with
  them, and what would a senior reviewer think of that decision?
- Which data source would you refuse to connect until the DPO signed off, and why that one
  specifically?

## Facilitator preparation

Reread the data inventory and event injects immediately before this session — this module leans
on them more heavily than most, and the debrief only works if you can immediately connect a
group's design choice back to a specific row or inject rather than discussing retrieval in the
abstract. Prepare a short worked example distinguishing recall failure from ranking failure using
a query unrelated to Northstar, since learners often need a clean example before they can apply
the distinction to the messier case data. Be ready to explain, in plain terms, why filtering a
model's output for restricted content is a weaker control than filtering what reaches the model
in the first place — this is the single most important technical point in the module and
learners who don't yet grasp it will design something the CISO would reject.
