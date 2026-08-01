# Facilitator Guide: Workflow and Agent Design

## Session goal

Design end-to-end workflows with bounded model responsibilities.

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

Make every group decompose Northstar's ten-step proposal process into categories (lookup,
transformation, judgement, approval gate) before they design anything. Groups that skip this and
go straight to "the model does steps 4 through 7" have not actually decided anything — they've
assigned a range of steps without justifying why each one belongs there. Push for a category
label on every step and ask them to defend the two or three they find hardest to classify.

Expect a strong pull toward calling the design "an agent" regardless of whether it does
multi-step planning. Ask directly: "does the next action ever depend on an uncertain result of
the previous one, or is this five steps in a fixed order?" Most groups' first design is the
latter, and that's fine — the point is recognising it, not being embarrassed by it. A group that
insists on agent framing for a fixed pipeline, when pressed, usually cannot describe what
decision the "agent" is actually making that a fixed sequence couldn't.

If your cohort has technical background, expect questions about MCP and orchestration
frameworks that go well beyond what this module needs. Redirect to the consultant-practical
framing: the useful skill is asking a vendor whether their tool integration is standards-based or
bespoke, and pushing back on orchestration complexity that isn't earned by the task, not
implementing a server yourself. If a learner starts describing MCP inaccurately (as, for example,
a specific vendor's product rather than an open protocol), correct this precisely — this is a
point where overclaiming is easy and damages credibility with technical clients.

The scope-creep event inject (automated pricing recommendations) is the strongest test of the
code-versus-model distinction in this module. If you introduce it, ask groups to identify which
part of pricing is a fixed rule and which part is judgement, and to explain why handing the whole
thing to a model would be a design error, not just a scope problem.

## Common misconceptions to challenge

- Agents are always more advanced than workflows.
- A model can safely decide anything if a prompt is detailed.
- Human review can be added informally.

## Debrief questions

- Which step of Northstar's proposal process was hardest to classify as code, model-assisted, or
  human gate, and what did your group ultimately decide? A strong answer explains the reasoning;
  a weak answer just states the classification.
- Did your design enforce "a human must approve every external proposal" outside the model, or
  only as a prompt instruction? What's the practical risk difference, especially given the
  model-change event in the case?
- Was your Northstar design genuinely agentic — does it make multi-step decisions based on
  uncertain intermediate results — or is it a fixed pipeline? Would you have described it
  differently before this session?
- If you specified this engagement's tool integrations in a statement of work, what would you ask
  about standards-based connectors versus bespoke ones, given the IT team's limited capacity for
  custom code?
- Where would an orchestration framework have added real value to your design, and where would it
  have added overhead with no corresponding benefit?

## Facilitator preparation

Reread the workflow-decomposition and code-versus-model sections of the lecture notes closely
before facilitating — this module is the easiest in the curriculum to accidentally teach as a
technology overview (agents, MCP, orchestration frameworks) rather than as a design-judgement
skill, and the debrief only works if you keep steering back to "why does this step belong here"
rather than "what tool would you use." If you are not confident explaining MCP accurately in one
or two sentences, review the lecture note's description before the session rather than
improvising — getting this wrong in front of a technically literate cohort costs credibility for
the rest of the module. Have the ten-step Northstar process and the scope-creep event inject
ready to hand out or project, since most of this session's value comes from applying the
classification exercise to concrete steps rather than discussing the framework abstractly.
