---
type: Practice
title: Go testing libraries
description: Stdlib testing only — table-driven t.Run subtests, golden files with -update — adding a library only for what stdlib can't do (rapid for properties, goleak for leaks); native go test -fuzz for fuzzing.
tags:
- go
- testing
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T21:54:05Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:54:20Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: tl-tree
  resource: https://github.com/jsdrews/tuilib/tree/1d8a223b06e955ae7bc8f3f9693088763ccc971c
  title: tuilib repository tree
- id: tb-gen
  resource: https://github.com/jsdrews/tui-builder/tree/4a8790d98d3cc19e9a7724644f683bd226dac3a5/internal/gen
  title: tui-builder internal/gen (golden tests)
x-pref-topic: go-testing
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 37
---

# Go testing libraries

- **Stdlib `testing` only.** No testify or assertion libraries:
  `if got != want { t.Errorf("…: got %v, want %v", got, want) }`.
- **Table-driven tests** with `t.Run` subtests.[^tl-tree]
- **Golden files** in `testdata/` with an `-update` flag for large outputs.[^tb-gen]
- **A library only for what stdlib can't do:** `pgregory.net/rapid` (property
  tests with shrinking), `go.uber.org/goleak` (goroutine leaks). Fuzz with
  native `go test -fuzz`.
- Strategy and tooling: [testing strategy](../testing-strategy.md).

## Recorded answer

Question 37 of the preference interview:[^interview]

> confirm -- what would testify buy us?

Follow-up, after the trade-offs were explained:

> ignore testify then

[^interview]: Preference interview, 2026-12-28
[^tl-tree]: tuilib repository tree
[^tb-gen]: tui-builder internal/gen (golden tests)
