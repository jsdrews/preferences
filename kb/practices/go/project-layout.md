---
type: Practice
title: Go project layout
description: Go repos follow golang-standards/project-layout — cmd/ for binaries, internal/ for private code, pkg/ only for code meant to be imported, plus api/, web/, deployments/, scripts/, test/ and docs/ as needed.
tags:
- go
- project-structure
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T21:31:48Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:54:20Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: layout
  resource: https://github.com/golang-standards/project-layout
  title: golang-standards/project-layout
- id: tl-tree
  resource: https://github.com/jsdrews/tuilib/tree/1d8a223b06e955ae7bc8f3f9693088763ccc971c
  title: tuilib repository tree
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: go-project-layout
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 33
---

# Go project layout

Follow [golang-standards/project-layout](https://github.com/golang-standards/project-layout).[^layout]
Use only the directories a project needs:

| Directory | Holds |
|---|---|
| `cmd/<name>/` | One `main` package per binary; little code beyond wiring. |
| `internal/` | Private application code, by package (`handler`, `store`, `model`, …). |
| `pkg/` | Only code meant to be imported by other modules (a library like tuilib). |
| `api/` | API specs (`openapi.yaml`). |
| `web/` | The web app. |
| `deployments/` | docker compose, infrastructure. |
| `migrations/`, `scripts/`, `test/`, `docs/`, `examples/` | As named. |

localscene follows it,[^localscene] and so does tuilib (`pkg/` for its public
packages, `internal/` for the rest).[^tl-tree]

## Recorded answer

Question 33 of the preference interview:[^interview]

> yes i would like to go over go practices. […] Example: this is how i like my go projects to be structured: https://github.com/golang-standards/project-layout

[^interview]: Preference interview, 2026-12-28
[^layout]: golang-standards/project-layout
[^localscene]: localscene (private case-study project)
[^tl-tree]: tuilib repository tree
