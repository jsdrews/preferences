---
type: Practice
title: Batch writes
description: Write many entities in one POST /<collection>/batch request; items succeed or fail independently, already-applied items are skipped so retries are safe, and the response reports every item's outcome in order.
tags:
- api
- http
- writes
- batch
- idempotency
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:49:29Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:53Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
x-pref-topic: api-batch-writes
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 60
---

# Batch writes

**Why:** throughput, and no client loop sending one request per entity.

- **Endpoint:** `POST /<collection>/batch` (e.g. `POST /orders/batch`).
- **Body:** `{items: [...]}`, with a maximum batch size stated in the spec.
- **Partial:** each item succeeds or fails on its own.
- **Idempotent:** an item that was already inserted or updated is **skipped**,
  not applied again and not an error, so a retried batch is safe
  ([idempotency](../architecture/idempotency.md)). Items carry stable keys
  (natural IDs) so the server can tell; the batch may also carry an
  `Idempotency-Key` ([writes](./writes.md)).
- **Response:** `200` with one result per item, in request order:
  `{results: [{status: created | updated | skipped | failed, id, problem}]}`,
  where `problem` is [Problem Details](./errors.md), present only on `failed`.
  Every outcome is reported; nothing fails silently
  ([error handling](../error-handling.md)).

## Recorded answer

Question 60 of the preference interview:[^interview]

> POST /events/batch. Partial is fine but as long as idempotent and previous updated/inserted are skipped

Final review, on the request and response shapes and the four statuses:

> confirm

[^interview]: Preference interview, 2026-12-28
