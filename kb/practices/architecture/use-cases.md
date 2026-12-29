---
type: Practice
title: Use cases live apart from delivery
description: Business operations live in application services; HTTP handlers, CLIs, TUIs and jobs are thin adapters that call them, so one use case serves every delivery without duplicated logic.
tags:
- architecture
- clean-architecture
- use-cases
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T21:59:03Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: use-case-layer
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 40
---

# Use cases live apart from delivery

- **Business operations are application services** (as in localscene).[^localscene]
- **Delivery is thin:** handlers, CLIs, TUIs and jobs turn input into a
  service call and the result into output.
- **One use case, many deliveries,** with no duplicated logic (the same job
  triggered from the API, the CLI or a schedule).
- **No business logic in handlers; no transport types in services.**

Part of the [dependency rule](./dependency-rule.md): delivery depends on use
cases, never the reverse.

## Recorded answer

Question 40 of the preference interview:[^interview]

> question 40: confirm.

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
