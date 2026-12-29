---
type: Practice
title: Plan non-trivial changes in a spec first
description: Non-trivial changes get a spec before code; the tool is undecided between OpenSpec, GitHub spec-kit, Matt Pocock's to-spec/to-tickets and pstack's architect.
tags:
- planning
- specs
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
- id: openspec
  resource: https://github.com/Fission-AI/OpenSpec
  title: OpenSpec
- id: spec-kit
  resource: https://github.com/github/spec-kit
  title: GitHub spec-kit
- id: mp-skills
  resource: https://github.com/mattpocock/skills
  title: Matt Pocock's agent skills
- id: pstack
  resource: https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack
  title: pstack skills (cursor/plugins)
x-pref-topic: change-planning
x-pref-axis: practices
x-pref-strength: mild
x-pref-interview-question: 26
---

# Plan non-trivial changes in a spec first

**Undecided.** The planning tool will be one of:

- OpenSpec[^openspec]
- GitHub spec-kit (`.specify/`, `specs/NNN-…/`)[^spec-kit]
- Matt Pocock's `to-spec` / `to-tickets`[^mp-skills]
- pstack's `architect`[^pstack]

Until decided: use whichever the repo already has. If it has none, ask which
one to use rather than picking.

## Recorded answer

Question 26 of the preference interview:[^interview]

> i am still deciding for this -- it will be one of these.

[^interview]: Preference interview, 2026-12-28
[^openspec]: OpenSpec
[^spec-kit]: GitHub spec-kit
[^mp-skills]: Matt Pocock's agent skills
[^pstack]: pstack skills (cursor/plugins)
