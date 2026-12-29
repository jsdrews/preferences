---
type: Practice
title: Go generics
description: Use generics where they remove real duplication across types (collections, typed containers like tuilib's remote.Seekable[T]); not for a single type or to look abstract.
tags:
- go
- generics
- design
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
- id: tl-remote
  resource: https://github.com/jsdrews/tuilib/tree/1d8a223b06e955ae7bc8f3f9693088763ccc971c/pkg/remote
  title: tuilib pkg/remote
x-pref-topic: go-generics
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 38
---

# Go generics

- Use them where they remove **real duplication across types**: collections,
  typed containers (`remote.Seekable[table.KeyedRow]`, `remote.Seekable[eventlog.Item]`).[^tl-remote]
- Not for a single type, and not to make code look abstract.

## Recorded answer

Question 38 of the preference interview:[^interview]

> Generics: agree

[^interview]: Preference interview, 2026-12-28
[^tl-remote]: tuilib pkg/remote
