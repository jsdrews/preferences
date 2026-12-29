---
type: Practice
title: Comments are few, short, and say why
description: Keep comments to a minimum; when one is needed it is concise and explains why (a constraint, a rejected alternative), never what the code already says.
tags:
- code-style
- comments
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
- id: tl-agents
  resource: https://github.com/jsdrews/tuilib/blob/1d8a223b06e955ae7bc8f3f9693088763ccc971c/AGENTS.md
  title: tuilib AGENTS.md
x-pref-topic: code-comments
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 22
---

# Comments are few, short, and say why

- **As few comments as possible.** Well-named code needs none.[^tl-agents]
- **When one is needed, it explains why:** the non-obvious reason, the
  constraint, or the alternative that was rejected.[^tb-agents]
- **Concise.** One or two plain sentences. No filler, no restating the code,
  no AI-sounding prose ([writing is concise](./concise-writing.md)).

## Recorded answer

Question 22 of the preference interview:[^interview]

> confirm. Comments should be kept to a minimum and should be concise. No slop in comments or documents -- as concise as possible.

[^interview]: Preference interview, 2026-12-28
[^tb-agents]: tui-builder AGENTS.md
[^tl-agents]: tuilib AGENTS.md
