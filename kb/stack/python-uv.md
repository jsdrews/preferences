---
type: Stack Choice
title: uv for anything Python
description: All Python work goes through uv — uv run by default, uv init/add/sync for projects, uv tool for CLIs — never pip or venv directly.
tags:
- python
- uv
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:20:46Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:58:00Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
x-pref-topic: python-tooling
x-pref-axis: stack
x-pref-strength: strong
x-pref-interview-question: 6
---

# uv for anything Python

- `uv run` by default, including scripts with inline dependency metadata.
- Projects: `uv init`, `uv add`, `uv sync`. CLI tools: `uv tool install`.
- Never pip, venv or poetry directly. A long-lived venv is a case-by-case exception, still managed by uv.
- Python is used selectively, at your discretion.

("uv install" in my answer means `uv tool install`.)

## Recorded answer

Question 6 of the preference interview:[^interview]

> confirm. uv should always be used for anything python. uv run, uv install, uv init (for python projects), uv sync, uv add, etc. Python will selectively be used by myself and all python venv management will be done with uv. I will prefer to do uv run over managing a python venv myself for most tasks (sometimes i will need to have a stable, consistent venv but, that is case by case)

Final review: "uv install" meant:

> uv tool install

[^interview]: Preference interview, 2026-12-28
