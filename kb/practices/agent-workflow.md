---
type: Practice
title: Agents work in clear, structured steps
description: I drive and agents assist — dry, unopinionated, doing tasks; workflows stand on their own without agents; repeatable work becomes deterministic scripts; correctness is proven; agents state goals before acting, don't assume and don't loop.
tags:
- agents
- autonomy
- workflow
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:53:34Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:53:34Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: notes-ai
  resource: personal-notes:Software/AI/Vibe Coding vs Agent Engineering
  title: Personal notes, Agentic Workflow (Ideal)
- id: tb-agents
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/AGENTS.md
  title: tui-builder AGENTS.md
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: agent-autonomy
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question:
- 27
- 64
---

# Agents work in clear, structured steps

## The developer drives

- Tools and skills enhance my workflow; I still drive the ideas and what
  happens.[^notes-ai]
- Reasoning is the human's job. Agents are assistants that do tasks: more dry,
  less opinionated. Their strength is doing and processing more than a human could.

## Agents are glue, not the system

- The workflow stands on its own, with or without agents: "we are leveraging
  agents, not designing a system around an agent."
- Not every process needs to be an agent skill.
- Software best practices of the last 40 years still hold; agents make some
  tasks more efficient.

## Automate incrementally, and make it deterministic

- Automate what makes sense first, then iterate; don't automate everything at once.
- Bake repeatable processes into static scripts or bespoke tools
  (skill → script, prose → something deterministic): more reliable, fewer tokens.

## Correctness is king; trust is earned

- Correctness must be proven ([testing strategy](./testing-strategy.md)).
- Build faith in agents over time, starting by formally proving features and
  code; recording intent is a next step.

## How agents act

In my words: don't assume things, and don't loop on actions without my
consideration. Workflows are well structured, and it is clear **when** an
agent will start doing something and **what goal** it is working towards.

What that means in practice:

- **Before acting, state the goal and the next steps.** Then do them.
- **Don't assume.** When a requirement, choice or fact is unclear, ask
  rather than pick.
- **Don't loop.** When an approach fails, stop and report what happened and
  the options, instead of retrying variations unprompted.
- **Ask first** before anything outside the task or hard to undo: installs
  ([installing tools](./installing-tools.md)), git writes
  ([I own git](./git-is-mine.md)), deleting files, paid calls, shared or
  production systems, destructive tasks such as resetting a database.[^localscene]
- **Stay in scope.** No refactoring around a feature or fix.[^tb-agents]

## Recorded answer

Questions 27 and 64 of the preference interview:[^interview]

> i dont like it when agents assume things and loop on actions without my consideration. I think workflows should be well structured and it should be clear when an agent will start doing something and the goal of what they are trying to do

> (Q64, on the "Agentic Workflow / Ideal" section of my notes, paraphrased above) confirm

Final review, on the five behaviours under "How agents act":

> confirm

[^interview]: Preference interview, 2026-12-28
[^notes-ai]: Personal notes, Agentic Workflow (Ideal)
[^localscene]: localscene (private case-study project)
[^tb-agents]: tui-builder AGENTS.md
