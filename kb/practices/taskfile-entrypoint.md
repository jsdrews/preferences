---
type: Practice
title: Taskfile is every repo's entrypoint
description: Every repo exposes its workflows as Taskfile tasks, and CI calls tasks instead of writing its own commands.
tags:
- taskfile
- ci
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
- id: tb-agents
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/AGENTS.md
  title: tui-builder AGENTS.md
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: task-runner
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 5
---

# Taskfile is every repo's entrypoint

- Build, test, lint, generate, run, deploy: each is a `task <name>` in the repo's `Taskfile.yml`.
- CI jobs run `task …`; they don't carry their own copies of commands. Logic lives in one place.
- Use [go-task](https://taskfile.dev/) (Taskfile), not Make, npm scripts or just.

**Why:** one entrypoint keeps commands consolidated, so local runs and CI can't drift.

**Applies when:** any repo where you choose the workflow tooling.

**Evidence:** tui-builder and tuilib both have a `Taskfile.yml`, and tui-builder's checks run as `task verify:smoke` / `task verify:formal`.[^tb-agents] localscene's `AGENTS.md` § Commands lists every workflow as a task.[^localscene]

## Recorded answer

Question 5 of the preference interview:[^interview]

> confirm. taskfile for everything. It should be the entrypoint of any repo. Ci should also call tasks as opposed to writing commands themselves (keeps things consolodated).

[^interview]: Preference interview, 2026-12-28
[^tb-agents]: tui-builder AGENTS.md
[^localscene]: localscene (private case-study project)
