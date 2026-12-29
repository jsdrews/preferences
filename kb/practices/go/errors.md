---
type: Practice
title: Go errors
description: Wrap errors with context using %w and check them with errors.Is/As; export sentinel errors for conditions callers act on; no panic outside impossible states; handle or return an error, never both.
tags:
- go
- errors
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T21:33:31Z'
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
x-pref-topic: go-errors
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 34
---

# Go errors

- **Wrap with context:** `fmt.Errorf("load user %q: %w", id, err)`. Check with
  `errors.Is` / `errors.As`, never by comparing strings.[^localscene]
- **Sentinel errors** (`var ErrNotFound = errors.New(…)`) for conditions
  callers act on, exported by the package that owns the condition.
- **No `panic`** outside truly impossible states; return errors.
- **Handle or return, never both:** don't log an error and also return it.
- Boundaries and silent failure: [error handling](../error-handling.md).

## Recorded answer

Question 34 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
