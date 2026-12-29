---
type: Stack Choice
title: Verification tooling
description: Verification is built with agent skills (pstack's create- and maintain-verification skills), real-binary journeys driven in tmux, and TLA+/TLC models, each behind a task.
tags:
- testing
- verification
- formal-methods
- tla-plus
- agents
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T20:57:54Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:58:00Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: pstack
  resource: https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack
  title: pstack skills (cursor/plugins)
- id: tb-taskfile
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/Taskfile.yml
  title: tui-builder Taskfile.yml
x-pref-topic: verification-tooling
x-pref-axis: stack
x-pref-strength: default
x-pref-interview-question: 20
---

# Verification tooling

- **Agent skills that build and maintain verification:** pstack's
  `create-verification-skill`, `maintain-verification-skill`,
  `create-formal-verification-skill`, `maintain-formal-verification-skill`
  and `statechart`.[^pstack] pstack isn't mine; it's published in
  [cursor/plugins](https://github.com/cursor/plugins).
- **Regular verification:** drive the real binaries the way a user does
  (tmux for TUIs), one journey per user-facing feature: `task verify:smoke`.[^tb-taskfile]
- **Formal verification:** TLA+ models checked with TLC, with a check that the
  model still matches the code: `task verify:formal`.[^tb-taskfile]
- Each runs behind a task, per the [testing strategy](../practices/testing-strategy.md).

*Open:* which other formal tools to adopt.

## Recorded answer

Question 20 of the preference interview:[^interview]

> pstack skills have been really good for creating formal and regular verification testing

[^interview]: Preference interview, 2026-12-28
[^pstack]: pstack skills (cursor/plugins)
[^tb-taskfile]: tui-builder Taskfile.yml
