---
type: Practice
title: Testing strategy
description: Use the cheapest test that catches the regression, run every test through Task so humans and CI run the same thing, gate tests that need outside resources, and cross-check rules written more than once; formal and user-level verification are being built out.
tags:
- testing
- verification
- ci
- taskfile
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
- id: tb-agents
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/AGENTS.md
  title: tui-builder AGENTS.md
- id: tb-taskfile
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/Taskfile.yml
  title: tui-builder Taskfile.yml
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: testing-strategy
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 20
---

# Testing strategy

## What I do now

- **Cheapest test that catches the regression.** Name the risk, then pick the
  lowest-fidelity test that would catch it: unit before combination before
  real-binary journeys.[^tb-agents]
- **Every test runs through Task** (`task test`, `task verify`, `task verify:smoke`,
  `task verify:formal`), so a person and CI run the same command.[^tb-taskfile]
  This is [Taskfile is every repo's entrypoint](./taskfile-entrypoint.md) applied to tests.
- **Gate tests that need outside resources** (a database, paid APIs) behind an
  environment variable, and use recorded fixtures instead of live paid calls.[^localscene]
- **When a rule is written in more than one place** (Go, SQL, TypeScript),
  an exhaustive cross-check test proves the copies agree.[^localscene]

## Where I'm taking it

- **More robust verification, set up in an organised, repeatable way**: both
  regular verification (driving the real program as a user would, e.g. tmux
  smoke journeys) and formal verification (model checking, e.g. TLA+).
- **Each kind runs through the Taskfile, in CI and by hand.** Agents may write
  the tests; people must be able to run and read them.
- **Agents are good at building these with skills.** The pstack skills for
  creating and maintaining verification have worked well
  ([verification tooling](../stack/verification-tooling.md)).
- **Open:** survey which formal tools are worth adopting.
- **Reference in progress:** a catalogue of test types, when each earns its
  cost and where to learn it (`factory/testing.md`). It isn't published yet;
  link it here once it is on GitHub.

## Recorded answer

Question 20 of the preference interview:[^interview]

> Testing: confirmed. Something i am trying to move forward with is updating my testing to be more robust […] pstack skills have been really good for creating formal and regular verification testing […] Ideally i will be able to set up some organzied ways of setting up these types of of tests. They should run through the taskfile and should be able to be run in CI and by humans. Agents can write them though. I also would like to look into what formal tools exist that i can encorporate for this.

[^interview]: Preference interview, 2026-12-28
[^tb-agents]: tui-builder AGENTS.md
[^tb-taskfile]: tui-builder Taskfile.yml
[^localscene]: localscene (private case-study project)
