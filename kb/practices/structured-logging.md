---
type: Practice
title: Structured logs with fields
description: Log structured records with fields, never formatted strings; JSON in production, text locally.
tags:
- logging
- observability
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
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: logging
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 10
---

# Structured logs with fields

- Log a message plus key/value fields (`"fetch failed", "source", id, "error", err`), never interpolated strings.
- JSON output in production, readable text locally, chosen by configuration.
- Levels mean something: error for something broken, warning for a retried skip.
- In Go the tool is `log/slog` ([Go services](../stack/go-services.md)).

**Applies when:** any service or long-running tool.

**Evidence:** localscene.[^localscene]

## Recorded answer

Question 10 of the preference interview:[^interview]

> strongly confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
