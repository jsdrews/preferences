---
type: Practice
title: API writes
description: POST creates (201 + Location) with Idempotency-Key for safe retries; PATCH is JSON Merge Patch; long work returns 202 with an operation resource; DELETE is idempotent 204; batch endpoints exist for writing many entities in one request.
tags:
- api
- http
- writes
- idempotency
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:07:13Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:53Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: rfc7396
  resource: https://www.rfc-editor.org/rfc/rfc7396
  title: RFC 7396, JSON Merge Patch
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: api-writes
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 59
---

# API writes

- **Create:** `POST` to the collection, returning `201` with the resource and
  a `Location` header.[^localscene]
- **Safe retries:** creating `POST`s accept an `Idempotency-Key` header; a
  retry returns the first result instead of a duplicate
  ([idempotency](../architecture/idempotency.md)).
- **Update:** `PATCH` with JSON Merge Patch[^rfc7396] (only sent fields change).
  `PUT` only to replace a whole resource.
- **Long-running work:** `202 Accepted` with a link to an operation resource
  (`/operations/{id}`) to poll or subscribe to; never hold a request open
  ([eventual consistency](../architecture/eventual-consistency.md)).
- **Delete:** `DELETE`, `204`, idempotent (already gone is not an error).
- **Batch writes:** writing many entities is one request, not a client loop
  of one request per entity, for throughput ([batch writes](./batch-writes.md)).

## Recorded answer

Question 59 of the preference interview:[^interview]

> agree but i usually like to have batch writes for throughput and avoiding looping over multiple entities and sending 1 request per each

[^interview]: Preference interview, 2026-12-28
[^rfc7396]: RFC 7396, JSON Merge Patch
[^localscene]: localscene (private case-study project)
