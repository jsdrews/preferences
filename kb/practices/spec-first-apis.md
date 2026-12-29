---
type: Practice
title: HTTP APIs are spec-first
description: An HTTP API starts as a hand-written OpenAPI spec, which is the source of truth; server and client code is generated from it.
tags:
- api
- openapi
- codegen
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
- id: ht-readme
  resource: https://github.com/jsdrews/http-api-template/blob/a8c06a640266b5dc099366fdbee3e4911525ac3f/README.md
  title: http-api-template README
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: api-design
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 9
---

# HTTP APIs are spec-first

- Write `api/openapi.yaml` first, by hand. It is the source of truth.
- Generate server code and every client from it; generated files are gitignored and never edited by hand. Handlers implement the generated interface.
- Clients call the API, not the database.
- Regeneration is a task (`task generate`), per [Taskfile is every repo's entrypoint](./taskfile-entrypoint.md).

The tools used are in [API code generation](../stack/api-codegen.md).

**Applies when:** building an HTTP API.

**Evidence:** localscene.[^localscene] http-api-template generates server and client from `openapi.yaml`.[^ht-readme]

## Recorded answer

Question 9 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
[^ht-readme]: http-api-template README
