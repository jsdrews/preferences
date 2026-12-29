---
type: Practice
title: One system of record; everything else is derived
description: Each fact has one system of record; caches, indexes, read models, generated code and docs are derived and rebuildable; keep raw inputs and derive views with rerunnable steps; never edit derived data directly.
tags:
- architecture
- data-intensive
- derived-data
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T22:09:08Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: ddia
  resource: https://dataintensive.net/
  title: Martin Kleppmann, Designing Data-Intensive Applications
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: derived-data
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 44
---

# One system of record; everything else is derived

- **Each fact has one system of record.**[^ddia] Caches, search indexes, read
  models, generated code and docs are derived data that can be rebuilt from it.
- **Keep raw inputs, derive the views,** with a rerunnable step: changing a
  rule means re-deriving, not hand-migrating (localscene keeps raw records and
  derives its views, and can refill derived fields from stored data).[^localscene]
- **Never edit derived data.** Fix the source or the derivation: generated
  code ([spec-first APIs](../spec-first-apis.md)), docs
  ([docs follow the code](../docs-follow-code.md)).

## Recorded answer

Question 44 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^ddia]: Martin Kleppmann, Designing Data-Intensive Applications
[^localscene]: localscene (private case-study project)
