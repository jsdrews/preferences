---
type: Practice
title: SOLID
description: Apply the SOLID principles from Clean Architecture in any language — one reason to change per module, extend without editing, honour contracts, depend only on what you use, and invert dependencies at boundaries.
tags:
- architecture
- clean-architecture
- solid
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T21:59:03Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: clean-arch-book
  resource: https://www.oreilly.com/library/view/clean-architecture-a/9780134494272/
  title: Robert C. Martin, Clean Architecture (2017), Part III
x-pref-topic: solid
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question:
- 39
- 40
---

# SOLID

The principles as *Clean Architecture* presents them.[^clean-arch-book] They
apply in any language; language-specific readings belong with that language
(for Go: [interfaces](../go/interfaces.md)).

| Principle | Means | In practice |
|---|---|---|
| **S**ingle responsibility | A module has one reason to change: one actor it serves. | One concern per module; split when two groups of people would ask for changes to the same code. |
| **O**pen–closed | Extend behaviour without editing code that works. | New behaviour arrives as a new case behind an existing seam, not as edits across callers. |
| **L**iskov substitution | An implementation honours the contract of what it replaces. | Every implementation of an abstraction behaves as its callers expect, including errors and edge cases. |
| **I**nterface segregation | Don't depend on what you don't use. | Abstractions are small and shaped by the code that uses them. |
| **D**ependency inversion | Policy doesn't depend on detail; both depend on abstractions. | The [dependency rule](./dependency-rule.md): invert at real boundaries. |

## Recorded answer

Questions 39 and 40 of the preference interview:[^interview]

> (Q39) Dependency inversion rule and SOLID concepts from clean architecture should be referenced too

> (Q40) solid should not be tied to a language like we have.

[^interview]: Preference interview, 2026-12-28
[^clean-arch-book]: Robert C. Martin, Clean Architecture (2017), Part III
