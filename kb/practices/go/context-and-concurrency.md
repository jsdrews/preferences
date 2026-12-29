---
type: Practice
title: Go context and concurrency
description: ctx is the first parameter of anything that blocks and is never stored; goroutines are rare, owned, awaited and cancellable; servers shut down gracefully; concurrent code runs under -race.
tags:
- go
- concurrency
- context
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T21:50:21Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:54:20Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: tl-agents
  resource: https://github.com/jsdrews/tuilib/blob/1d8a223b06e955ae7bc8f3f9693088763ccc971c/AGENTS.md
  title: tuilib AGENTS.md (rule 12)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: go-concurrency
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 36
---

# Go context and concurrency

- **`ctx context.Context` first** in anything that does I/O or can block.
  Pass it down; never store it in a struct. `context.Background()` only at the
  top (`main`, tests).
- **Goroutines are rare and owned.** The starter waits for them
  (`sync.WaitGroup`, `errgroup`) and can cancel them through `ctx`. One
  goroutine owns a stream; nothing else touches the state it feeds.[^tl-agents]
- **Graceful shutdown** on a signal (`srv.Shutdown(ctx)`).[^localscene]
- **`go test -race`** for concurrent code; ordering bugs get a formal model
  ([verification tooling](../../stack/verification-tooling.md)).

## Recorded answer

Question 36 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
[^tl-agents]: tuilib AGENTS.md (rule 12)
