---
type: Stack Choice
title: Terminal UIs are built with tuilib
description: tuilib provides components and styling for about 99% of terminal UIs, with Bubble Tea as the runtime; gaps are fixed in tuilib.
tags:
- tui
- go
- tuilib
- bubbletea
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T20:39:30Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:58:00Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: tl-agents
  resource: https://github.com/jsdrews/tuilib/blob/1d8a223b06e955ae7bc8f3f9693088763ccc971c/AGENTS.md
  title: tuilib AGENTS.md
- id: tb-agents
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/AGENTS.md
  title: tui-builder AGENTS.md
x-pref-topic: tui-framework
x-pref-axis: stack
x-pref-strength: strong
x-pref-interview-question: 2
---

# Terminal UIs are built with tuilib

- [tuilib](https://github.com/jsdrews/tuilib) provides the components, and its themes and palettes cover styling. Use them rather than Lip Gloss directly.
- [Bubble Tea](https://github.com/charmbracelet/bubbletea) is the runtime and event system only.
- When tuilib lacks something, **plan a change to tuilib** rather than working around it in the app.
- Follow tuilib's own rules and anti-patterns (its `AGENTS.md`).[^tl-agents]

**Evidence:** tui-builder builds its UI entirely from tuilib.[^tb-agents]

## Recorded answer

Question 2 of the preference interview:[^interview]

> confirm. tuilib is meant to be the main use of components. Bubbletea is mainly the runtime/event system. lipgloss used for styling but, tuilib covers that already with it's themes and pallettes. 99% of the time tuilib should be able to provide everything and bubbletea the runtime. Any time we are lacking in something from tuilib, we should make a plan to update it

[^interview]: Preference interview, 2026-12-28
[^tl-agents]: tuilib AGENTS.md
[^tb-agents]: tui-builder AGENTS.md
