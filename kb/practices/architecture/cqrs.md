---
type: Practice
title: CQRS — writes upstream, views downstream
description: Always keep raw writes separate from derived views; use full CQRS (separate command and read models) selectively, where the domain is complex enough — views are derived downstream, tailored per business need, and re-derived instead of migrated.
tags:
- architecture
- cqrs
- data-intensive
- derived-data
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:41:23Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: notes-cqrs
  resource: personal-notes:Software/Event Driven Architecture/CQRS
  title: Personal notes, CQRS (when to use, deep in the tool bag)
- id: cqrs
  resource: https://martinfowler.com/bliki/CQRS.html
  title: Martin Fowler, CQRS
x-pref-topic: cqrs
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 48
---

# CQRS — writes upstream, views downstream

- **Separate the write model from read models.**[^cqrs] Writes record what
  happened; reads happen downstream.
- **Views are tailored** to each business requirement, rather than one model
  serving every query.
- **Views are re-derived, not migrated.** Changing a view means rebuilding it
  from the write side, which is
  [one system of record; everything else is derived](./derived-data.md)
  applied to reads.

**Principle always, pattern selectively.** The separation of raw writes from
derived views always applies. Full CQRS (its own command and read models,
possibly separate stores) is "deep in the tool bag": use it where the domain
is complex enough, not for simple domains or plain CRUD, and apply it to the
parts of a system where it pays.[^notes-cqrs] CQRS has good principles, but it
isn't an ideal to build against every time.

**Read models live in the same store as the writes** (views or tables in the
same database) until a split is proven necessary.

## Recorded answer

Question 48 of the preference interview:[^interview]

> I think this ties into an earlier question: separating reads and writes means that you can rederive the view as opposed to migrating everything. I think cqrs is good for this. The reads happen downstream and you can tailor the views per business requirements

Final review, reconciling with my notes (option 1, principle always, pattern selectively):

> 1

> also for cqrs -- it has good principles but, doesnt need to be an ideal that we build against always

> (where read models live) same as writes until proven should split

[^interview]: Preference interview, 2026-12-28
[^cqrs]: Martin Fowler, CQRS
[^notes-cqrs]: Personal notes, CQRS (when to use, deep in the tool bag)
