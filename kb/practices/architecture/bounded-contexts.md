---
type: Practice
title: Bounded contexts
description: A larger system splits into bounded contexts, each with one meaning per term, its own model and glossary; contexts talk through explicit translated interfaces, and small projects start as one context.
tags:
- architecture
- domain-driven-design
- bounded-context
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T22:00:02Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: ddd
  resource: https://martinfowler.com/bliki/BoundedContext.html
  title: Martin Fowler, BoundedContext
- id: tb-agents
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/AGENTS.md
  title: tui-builder AGENTS.md
x-pref-topic: bounded-contexts
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 41
---

# Bounded contexts

- **Split a larger system into bounded contexts:**[^ddd] areas where every term
  has one meaning, each with its own model and
  [glossary](../domain-vocabulary.md) (`GLOSSARY-MAP.md` indexes them).
- **The same word can mean different things in two contexts.** Each glossary
  says which meaning it uses.
- **Contexts talk through explicit, translated interfaces** (an API, events,
  a mapping layer), never shared internal models or tables.
- **Start with one context.** Split when two meanings actually collide.

**Example:** tui-builder and tuilib are two contexts with their own glossaries
(both define Refusal, Comparison, Menu and Surface), and tui-builder translates
its `WindowQuery` into tuilib's types at one seam rather than importing them.[^tb-agents]

## Recorded answer

Question 41 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^ddd]: Martin Fowler, BoundedContext
[^tb-agents]: tui-builder AGENTS.md
