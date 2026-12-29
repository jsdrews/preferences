---
type: Practice
title: API casing follows the implementation language
description: An API's casing follows its implementation language — Python APIs are snake_case throughout, all other APIs camelCase throughout (JSON fields, query parameters, path parameters); Python code is always snake_case.
tags:
- api
- naming
- python
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:48:02Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:53Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: api-casing
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 54
---

# API casing follows the implementation language

The spec is language-agnostic, but an API's casing follows the style of the
language it's implemented in:

| Implemented in | JSON fields | Query parameters | Path parameters |
|---|---|---|---|
| Python | snake_case (`start_time`) | snake_case (`source_id`) | snake_case (`{event_id}`) |
| Anything else (Go, …) | camelCase (`startTime`) | camelCase (`sourceId`) | camelCase (`{eventId}`) |

This applies to every name in the other API concepts: `next_cursor` /
`nextCursor`, `timeout_ms` / `timeoutMs`, and the comparison syntax in
[filtering](./filtering-and-sorting.md). Older APIs (localscene's included[^localscene]) may predate this standard.

Python code itself is always snake_case (PEP 8).

## Recorded answer

Question 54 of the preference interview:[^interview]

> confirm -- python gets snake case always

Clarified:

> i meant both -- but b makes sense in this context. APIs written in python should conform to it's language style (even if APIs are spec'd agnostic to language of implimentation)

Final review, on non-Python APIs:

> camel case for apis not python

> (camelCase throughout, including nextCursor and timeoutMs) agree

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
