---
type: Practice
title: Small, focused libraries over frameworks
description: Prefer small libraries that each do one thing over large frameworks that own the program's structure.
tags:
- dependencies
- design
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
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: dependency-policy
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 10
---

# Small, focused libraries over frameworks

- Reach for a focused library (a router, a rate limiter, a UUID package) rather than a framework.
- In Go web services: no Gin, Echo or Fiber ([Go services](../stack/go-services.md)).

**Applies when:** choosing dependencies.

**Evidence:** localscene's dependencies.[^localscene]

## Recorded answer

Question 10 of the preference interview:[^interview]

> strongly confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
