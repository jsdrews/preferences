---
type: Practice
title: Go interfaces
description: Concrete types first — accept interfaces, return structs; interfaces are small, defined and usually unexported by the consumer, and added only when a second implementation or a boundary needs one, never just for mocking.
tags:
- go
- interfaces
- design
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T21:48:48Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:54:20Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: go-interfaces
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 35
---

# Go interfaces

- **Concrete first.** Constructors take and return concrete types
  (`handler.New(s *store.Store, …) *Handler`).[^localscene]
- **Accept interfaces, return structs.**
- **Interfaces are small and belong to the consumer** that needs them, usually
  unexported (small row-scanning and query interfaces inside a store package).[^localscene]
- **Add one only when needed:** a second implementation, or a real boundary.
  Never an interface for a single implementation, and never just to mock in tests.

## Recorded answer

Question 35 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
