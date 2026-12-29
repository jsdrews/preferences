---
type: Practice
title: A shared domain vocabulary defines the codebase
description: Each codebase is defined by a well-designed domain vocabulary (a glossary with terms to avoid) built with domain-modelling principles, and code, docs, plans and agents use it consistently.
tags:
- domain-modeling
- ubiquitous-language
- glossary
- docs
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
- id: mp-skills
  resource: https://github.com/mattpocock/skills
  title: Matt Pocock's agent skills (mattpocock/skills)
- id: tb-context
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/CONTEXT.md
  title: tui-builder CONTEXT.md
x-pref-topic: domain-vocabulary
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 24
---

# A shared domain vocabulary defines the codebase

- **Every codebase has a written domain vocabulary**: each term defined once,
  with the synonyms to avoid. Code, docs, plans and agents use those words.[^tb-context]
- **Built with domain-modelling principles** (a ubiquitous language, in
  Domain-Driven Design's terms), not a list of jargon.
- **Current tool:** Matt Pocock's skills, `domain-modeling` and
  `grill-with-docs`.[^mp-skills] The approach matters more than the tool: if
  not this, something else that defines the codebase with a well-designed
  vocabulary.
- **File name:** `GLOSSARY.md` (`GLOSSARY-MAP.md` for several contexts). As of
  mattpocock-skills 1.3.1 the skills read only these names. `CONTEXT.md`, used
  by tui-builder and tuilib, is the earlier name.

## Recorded answer

Question 24 of the preference interview:[^interview]

> confirm (for the most part) - this is from a skill by matt pocock - If not this there should be something that defines the codebase using well designed vocabularies and good domain modelling principles

[^interview]: Preference interview, 2026-12-28
[^mp-skills]: Matt Pocock's agent skills (mattpocock/skills)
[^tb-context]: tui-builder CONTEXT.md
