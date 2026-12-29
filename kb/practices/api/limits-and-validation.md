---
type: Practice
title: API limits and runtime validation
description: Requests are validated against the OpenAPI spec by middleware because generated code doesn't enforce its bounds; every input is bounded; callers are rate-limited with 429 and Retry-After; limits are documented in the spec.
tags:
- api
- validation
- rate-limiting
- openapi
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:09:46Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:53Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: kin-openapi
  resource: https://github.com/getkin/kin-openapi
  title: getkin/kin-openapi
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: api-limits
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 62
---

# API limits and runtime validation

- **The spec is enforced at runtime:** validate requests against the OpenAPI
  spec in middleware (e.g. kin-openapi's validator),[^kin-openapi] because
  generated code doesn't check the spec's bounds (localscene enforces bounds
  by hand today).[^localscene]
- **Bound every input:** page and batch size, string lengths, query string
  (414 over a limit, e.g. 2 KB), request body.
- **Rate-limit per caller** (httprate): `429` with `Retry-After`; stricter on
  public routes ([errors](./errors.md)).
- **Document every limit in the spec.**

## Recorded answer

Question 62 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
[^kin-openapi]: getkin/kin-openapi
