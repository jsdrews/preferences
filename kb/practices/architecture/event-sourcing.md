---
type: Practice
title: Event sourcing — append-only raw events, derived state
description: The principle I want to adopt — an append-only log of raw domain events where current state is a replay and every view a derivation; full event sourcing is for where history matters, not plain CRUD, and isn't yet used in my projects.
tags:
- architecture
- event-sourcing
- event-driven
- derived-data
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T22:33:51Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: notes-es
  resource: personal-notes:Software/Event Driven Architecture/Event Sourcing
  title: Personal notes, Event Sourcing
- id: fowler-es
  resource: https://martinfowler.com/eaaDev/EventSourcing.html
  title: Martin Fowler, Event Sourcing
x-pref-topic: event-sourcing
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 50
---

# Event sourcing — append-only raw events, derived state

**The principle I want to adopt** (not yet used in a project):

- **The event log is append-only,** and the head of state is a replay of
  everything in it (with snapshots for speed).[^fowler-es]
- **Events are kept raw;** every view is a derivation of the log
  ([derived data](./derived-data.md), [CQRS](./cqrs.md)).

**When to go further, to full event sourcing:**[^notes-es]

- Where history itself matters: audit, "what did we know then", rebuilding
  views as rules change. Not for plain CRUD.
- Events are domain facts in the past tense (`PolicyRenewed`), not CRUD
  changes (`PolicyUpdated`); "CRUD sourcing" is the anti-pattern.
- An integration log between services
  ([events between services](./event-driven.md)) is not event sourcing;
  event sourcing is how one service stores its own state.

## Recorded answer

Question 50 of the preference interview:[^interview]

> confirm. Event sourcing I have not reached for yet but have wanted to adopt some of it's principles in different projects. I like the idea of the event log as append only and the head of state is a replay of everything. Again I mainly like the principle of events kept raw and views being derivations of the raw event log

[^interview]: Preference interview, 2026-12-28
[^notes-es]: Personal notes, Event Sourcing
[^fowler-es]: Martin Fowler, Event Sourcing
