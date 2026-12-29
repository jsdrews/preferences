---
type: Practice
title: API pagination
description: Seekable collections page with limit/offset and return a total; anchored collections page with an opaque cursor (after/before) and no total; lists always return an object envelope; no page numbers or Link-header paging.
tags:
- api
- pagination
- http
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:48:02Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:53Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: tl-context
  resource: https://github.com/jsdrews/tuilib/blob/1d8a223b06e955ae7bc8f3f9693088763ccc971c/CONTEXT.md
  title: tuilib glossary (Seekable, Anchored)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: api-pagination
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 56
---

# API pagination

Two kinds of collection (tuilib's vocabulary):[^tl-context]

| Kind | When | Request | Response |
|---|---|---|---|
| **Seekable** | Item N can be fetched directly; the total is known | `limit`, `offset` | `{<items>, total}` |
| **Anchored** | No reliable total; walked from an edge (logs, feeds) | `limit`, `after` or `before` (opaque cursor) | `{<items>, nextCursor, prevCursor}` |

- **`limit` is bounded,** with a default (e.g. 50, max 200), enforced in the
  handler.[^localscene]
- **Lists always return an object envelope**, never a bare array, so fields
  can be added without breaking clients ([schema evolution](../architecture/schema-evolution.md)).
- Names follow [casing](./casing.md) (`next_cursor` in Python APIs).
- **No page numbers,** and no `Link` headers as the primary mechanism.

## Recorded answer

Question 56 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
[^tl-context]: tuilib glossary (Seekable, Anchored)
