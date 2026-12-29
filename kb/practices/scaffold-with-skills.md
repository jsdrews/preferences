---
type: Practice
title: Scaffold new projects with agent skills
description: Project scaffolding is shifting from cookiecutter/cruft templates to agent skills; don't reach for cruft by default.
tags:
- scaffolding
- agents
- templates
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
- id: ht-readme
  resource: https://github.com/jsdrews/http-api-template/blob/a8c06a640266b5dc099366fdbee3e4911525ac3f/README.md
  title: http-api-template README
x-pref-topic: project-scaffolding
x-pref-axis: practices
x-pref-strength: mild
x-pref-interview-question: 13
---

# Scaffold new projects with agent skills

- Past practice: generate projects from a cookiecutter template with `cruft create`.
- Direction: put scaffolding knowledge in agent skills instead.
- Don't propose a cruft template for a new project unless asked.

**Evidence:** http-api-template is a cookiecutter template created with `cruft`.[^ht-readme]

## Recorded answer

Question 13 of the preference interview:[^interview]

> somewhat confirm. This is an older practice that i dont think will happen as much with the dawn of agentic workflows. I would likely shift things to skills.

[^interview]: Preference interview, 2026-12-28
[^ht-readme]: http-api-template README
