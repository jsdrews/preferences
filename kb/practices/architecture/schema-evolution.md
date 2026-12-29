---
type: Practice
title: Schemas and APIs evolve compatibly
description: Data formats and APIs stay backward and forward compatible — add optional fields, never rename, reuse or retype in place, deprecate before removing — and a breaking change is explicit, versioned and recorded with a migration.
tags:
- architecture
- data-intensive
- compatibility
- api
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T22:10:18Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: ddia
  resource: https://dataintensive.net/
  title: Martin Kleppmann, Designing Data-Intensive Applications, ch. 4
x-pref-topic: schema-evolution
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 45
---

# Schemas and APIs evolve compatibly

- **Compatible both ways:**[^ddia] new code reads old data (backward), old code
  tolerates new data (forward).
- **Add, don't change:** new fields are optional; never rename, reuse or retype
  a field in place. Deprecate, then remove later.
- **Breaking changes are explicit:** a new API version or a migration path,
  recorded in the [changelog](../changelog.md) with a migration note.
- **Database schemas** evolve by [fix-forward migrations](../fix-forward-migrations.md).
- The API contract is the spec ([spec-first APIs](../spec-first-apis.md)).

## Recorded answer

Question 45 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^ddia]: Martin Kleppmann, Designing Data-Intensive Applications, ch. 4
