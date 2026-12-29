---
type: Practice
title: Knowledge bundle conventions
description: Knowledge lives in OKF bundles under kb/, preferences use the practices/stack/infra axes, and published bundles link to GitHub, never local paths.
tags:
- okf
- knowledge
- agents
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
x-pref-topic: knowledge-bundles
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 16
---

# Knowledge bundle conventions

- A repo's bundle lives in `kb/` at its root (not hidden, not `okf/`).
- Preference bundles (personal, company, team, project) share the axes `practices/`, `stack/` and `infra/`, and combine by layering, topic by topic (`x-pref-topic`). The rules are in the [root index](../index.md).
- Projects cited as evidence link to their GitHub URL, pinned to a commit, never to a local path.

## Recorded answer

Question 13 of the preference interview:[^interview]

> confirm kb/ … any of my projects should link to the github url of where to find them as I will likely publish this bundle […].

[^interview]: Preference interview, 2026-12-28
