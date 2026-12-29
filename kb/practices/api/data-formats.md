---
type: Practice
title: API data formats
description: Timestamps are RFC 3339 UTC instants (date-time) and plain dates are date; IDs are opaque strings — UUIDs for generated entities, slugs for natural keys; enums are lower-case strings; durations are ISO 8601 or integers with the unit in the name.
tags:
- api
- formats
- time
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
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: api-data-formats
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 58
---

# API data formats

| Data | Format | Example |
|---|---|---|
| Instant | RFC 3339 in UTC, `format: date-time` | `2026-12-28T20:20:06Z` |
| Calendar date | `format: date` | `2026-12-28` |
| Generated ID | UUID string, `format: uuid` | `3f1c…` |
| Natural key | readable slug | `acme-corp` |
| Enum | lower-case string, listed in the spec | `pending` |
| Duration | ISO 8601, or an integer with the unit in the name | `PT1H30M`, `timeoutMs` (`timeout_ms` in Python APIs) |

- Never epoch numbers, and never a local time without an offset
  ([time](../architecture/time.md)).
- **IDs are opaque:** clients never parse them.
- As in localscene's API.[^localscene]

## Recorded answer

Question 58 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
