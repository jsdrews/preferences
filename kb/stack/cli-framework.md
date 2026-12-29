---
type: Stack Choice
title: CLIs use cobra
description: cobra for almost every CLI; pflag or the stdlib flag package for quick, small tools.
tags:
- cli
- go
- cobra
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T20:39:30Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:58:00Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: cli-framework
x-pref-axis: stack
x-pref-strength: strong
x-pref-interview-question: 3
---

# CLIs use cobra

- [cobra](https://github.com/spf13/cobra) for about 99% of CLIs.
- `pflag` or stdlib `flag` for quick, small command-line tools.

**Evidence:** tui-builder's and localscene's CLIs.[^localscene]

## Recorded answer

Question 3 of the preference interview:[^interview]

> confirm. cobra for 99% of clis. pflag and flag for quick command line tools.

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
