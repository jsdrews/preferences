---
type: Practice
title: API errors are RFC 9457 Problem Details
description: Errors are returned as RFC 9457 Problem Details (application/problem+json); 400 malformed and 422 unservable are refusals not to retry, 404 missing, 409 conflict, 5xx/429/timeouts the only retryable errors; never 200 with an error body.
tags:
- api
- errors
- http
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T22:50:05Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:53Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: rfc9457
  resource: https://www.rfc-editor.org/rfc/rfc9457
  title: RFC 9457, Problem Details for HTTP APIs
- id: tb-sources
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/docs/reference/sources.md
  title: tui-builder sources reference (refusal, retry)
x-pref-topic: api-errors
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 55
---

# API errors are RFC 9457 Problem Details

- **Every error body is a Problem Details object**[^rfc9457] with content type
  `application/problem+json`: `type` (a URI identifying the problem),
  `title`, `status`, `detail`, `instance`, plus extension members as needed.
- **Status codes:**

| Status | Meaning | Client retries? |
|---|---|---|
| 400 | Malformed request | No (a refusal) |
| 422 | Valid request the server won't serve | No (a refusal) |
| 404 | Doesn't exist | No |
| 409 | Conflict, or already running | No |
| 429 | Rate limited | Yes, after backoff |
| 5xx, timeouts | Server failure | Yes, with backoff |

- **Never `200` with an error in the body.**
- Retry behaviour matches [idempotency and retries](../architecture/idempotency.md)
  and tui-builder's Refusal handling.[^tb-sources]

## Recorded answer

Question 55 of the preference interview:[^interview]

> RFC 9457 Problem Details is how errors should be returned. agree with status codes

[^interview]: Preference interview, 2026-12-28
[^rfc9457]: RFC 9457, Problem Details for HTTP APIs
[^tb-sources]: tui-builder sources reference (refusal, retry)
