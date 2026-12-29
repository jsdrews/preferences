---
type: Practice
title: Docs follow the code
description: Code is the source of truth and docs reflect it, for people and agents; update docs in the same change as the behaviour, and don't create new doc files unless asked.
tags:
- docs
- writing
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
x-pref-topic: documentation
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 23
---

# Docs follow the code

- **Code is the source of truth. Truth flows code → docs.** When they
  disagree, the code is right and the docs are fixed.
- **Docs are the entry point** to understanding the code, for people and agents.
- **Generate docs from code where possible** (reference pages, API docs from
  the spec); hand-written docs explain and point into the code.
- **Update docs in the same change** as the behaviour they describe.[^tb-agents]
- **No new doc files unless asked.**[^tb-agents]
- Written per [writing is concise](./concise-writing.md).

## Recorded answer

Question 23 of the preference interview:[^interview]

> confirm. Docs are often compiled to reflect the code for human users to interface and for agents as well. Docs give a reflection of the code. Code is source of truth. Docs are a entrypoint into understanding the code. Source of truth should flow code -> docs

Final review, on generating docs from code where possible:

> confirm

[^interview]: Preference interview, 2026-12-28
[^tb-agents]: tui-builder AGENTS.md
