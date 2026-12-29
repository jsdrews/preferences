---
type: Stack Choice
title: Go service libraries
description: Go services use chi for routing, go-chi/httprate for rate limiting and log/slog for logs — no web frameworks.
tags:
- go
- http
- services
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
x-pref-topic: http-server
x-pref-axis: stack
x-pref-strength: strong
x-pref-interview-question: 10
---

# Go service libraries

- Routing: [chi](https://github.com/go-chi/chi). Rate limiting: [httprate](https://github.com/go-chi/httprate).
- Logging: `log/slog`, per [structured logs](../practices/structured-logging.md).
- No Gin, Echo or Fiber, per [small libraries over frameworks](../practices/small-libraries-over-frameworks.md). (http-api-template uses Gin; that is not a preference.)

**Evidence:** localscene.[^localscene]

## Recorded answer

Question 10 of the preference interview:[^interview]

> strongly confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
