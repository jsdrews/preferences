---
type: Practice
title: The domain model lives in code
description: Domain rules are defined once in the domain model and every other copy is derived or cross-checked; domain concepts get value types; aggregates are consistency boundaries changed through their root; external data is parsed into domain types at the boundary.
tags:
- architecture
- domain-driven-design
- domain-model
- types
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T22:04:48Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: aggregate
  resource: https://martinfowler.com/bliki/DDD_Aggregate.html
  title: Martin Fowler, DDD_Aggregate
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: domain-model
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 42
---

# The domain model lives in code

- **Each domain rule is defined once** in the domain model. Any other copy
  (SQL, another language) is derived from it or proven equal by a test
  (localscene cross-checks one rule written in three languages).[^localscene]
- **Value types for domain concepts** instead of bare strings and numbers,
  making illegal states unrepresentable where that's cheap.
- **Aggregates are consistency boundaries,** changed only through their root
  so their rules can't be bypassed.[^aggregate]
- **Parse external data into domain types at the boundary**
  ([error handling](../error-handling.md)); don't pass it around raw.

Vocabulary comes from the [glossary](../domain-vocabulary.md); the model sits
at the centre of the [dependency rule](./dependency-rule.md).

## Recorded answer

Question 42 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
[^aggregate]: Martin Fowler, DDD_Aggregate
