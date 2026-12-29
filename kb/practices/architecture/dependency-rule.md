---
type: Practice
title: Dependencies point inward
description: Clean Architecture's dependency rule — domain code imports nothing from delivery or infrastructure; where the domain needs infrastructure, invert the dependency with a small interface the domain owns; enforce boundaries in CI.
tags:
- architecture
- clean-architecture
- dependency-inversion
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T21:59:12Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: clean-arch
  resource: https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html
  title: Robert C. Martin, The Clean Architecture (2012)
- id: tb-boundary
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/scripts/check-data-layer-boundary.sh
  title: tui-builder check-data-layer-boundary.sh
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: dependency-direction
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 39
---

# Dependencies point inward

- **The dependency rule:**[^clean-arch] domain packages import nothing from
  delivery (HTTP handlers, CLI, TUI) or infrastructure (database, API
  clients). Those depend on the domain, never the reverse.
- **Dependency inversion where the domain needs infrastructure:** the domain
  declares a small interface for what it needs, and infrastructure implements
  it. Elsewhere, depend on concrete code (for Go:
  [interfaces](../go/interfaces.md)).
- **Enforce it in CI** with an import-boundary check, not by convention
  (tui-builder's data layer never imports the TUI).[^tb-boundary]

**Example (Go):** in localscene, most domain packages import nothing internal,
but one imports the store, so that domain logic depends on the database.
Inverting it is an interface owned by the domain package that the store
satisfies.[^localscene]

See also [SOLID](./solid.md) and [use cases](./use-cases.md).

## Recorded answer

Question 39 of the preference interview:[^interview]

> confirm. Dependency inversion rule and SOLID concepts from clean architecture should be referenced too

[^interview]: Preference interview, 2026-12-28
[^clean-arch]: Robert C. Martin, The Clean Architecture (2012)
[^tb-boundary]: tui-builder check-data-layer-boundary.sh
[^localscene]: localscene (private case-study project)
