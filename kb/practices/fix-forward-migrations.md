---
type: Practice
title: Migrations fix forward
description: Never edit an applied migration; fix forward with a new one, and don't write down migrations.
tags:
- database
- migrations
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
x-pref-topic: schema-migrations
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 11
---

# Migrations fix forward

- An applied migration is never edited. A mistake is fixed by the next migration.
- No down migrations.
- Migrations ship with the service and run by a command (a task), not by hand.

**Applies when:** any schema-managed store.

**Evidence:** localscene.[^localscene]

## Recorded answer

Question 11 of the preference interview:[^interview]

> confirm (part of the database answer)

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
