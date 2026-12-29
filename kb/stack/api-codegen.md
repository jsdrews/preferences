---
type: Stack Choice
title: API code generation tools
description: Go servers are generated with oapi-codegen (chi server, models, embedded spec); TypeScript clients with openapi-typescript and openapi-fetch.
tags:
- api
- openapi
- codegen
- go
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
x-pref-topic: api-codegen
x-pref-axis: stack
x-pref-strength: default
x-pref-interview-question: 9
---

# API code generation tools

- Go: [oapi-codegen](https://github.com/oapi-codegen/oapi-codegen) with `chi-server`, `models` and `embedded-spec`, into a gitignored `*.gen.go`.
- TypeScript: `openapi-typescript` for types, `openapi-fetch` for calls.
- The practice behind this is [spec-first APIs](../practices/spec-first-apis.md).

**Evidence:** localscene.[^localscene]

## Recorded answer

Question 9 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
