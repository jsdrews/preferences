---
type: Practice
title: Time is stored as UTC instants
description: Store instants in UTC and never a local time without its zone; convert only for display, on the clock that matters to the user; no code assumes a timezone; time rules are defined once and tested at DST, midnight and unusual zones.
tags:
- architecture
- data-intensive
- time
- timezones
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T22:10:51Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: time-handling
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 46
---

# Time is stored as UTC instants

- **Store instants in UTC.** Never store a local time without its zone.
- **Convert for display only,** on the clock that matters (the clock of the place the
  data is about, whoever is looking).
- **No code assumes a timezone or a place.** Zones come from data (an IANA
  zone on the record).
- **Time rules are defined once** ([domain model](./domain-model.md)) and tested
  at the edges: DST changes, midnight, unusual zones (localscene sweeps one
  rule at 15-minute steps across years and zones).[^localscene]

## Recorded answer

Question 46 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
