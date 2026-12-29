---
type: Practice
title: API filtering and sorting
description: Equality filters are field=value with comma-separated values ORed and fields ANDed; comparisons use the same operators in each language's style — start_time__gte (Python) or startTime[gte] (others); free text is one text parameter; sort=field,-other, with unsupported sorts refused with 422.
tags:
- api
- filtering
- sorting
- http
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
- id: tb-filterops
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/docs/reference/sources.md
  title: tui-builder sources reference (filter_ops)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: api-filtering
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 57
---

# API filtering and sorting

| Need | Form | Example |
|---|---|---|
| Equality | `field=value` | `status=open` |
| Any of | comma-separated (OR within a field) | `status=open,pending` |
| Several fields | ANDed | `status=open&region=eu` |
| Comparison (Python APIs) | Django-style suffix | `created_at__gte=2026-12-01`, `name__icontains=widget` |
| Comparison (other APIs) | bracket operator | `createdAt[gte]=2026-12-01`, `name[icontains]=widget` |
| Free text | one `text` parameter | `text=blue widget` |
| Sort | `sort=field,-other` (`-` = descending) | `sort=-createdAt,name` |

- **Sortable fields are listed in the spec.** An unsupported sort is refused
  with 422 ([errors](./errors.md)).
- **Operators** are the same everywhere: `eq`, `ne`, `gt`, `gte`, `lt`,
  `lte`, `icontains`. Only the syntax follows [casing](./casing.md).
- tui-builder's `filter_ops` templates the parameter name, so its windowed
  tables drive either form (`"${column.value}__gte"` or `"${column.value}[gte]"`).[^tb-filterops]
- Older APIs (localscene's included[^localscene]) may predate this standard.
- Field names follow [casing](./casing.md).

## Recorded answer

Question 57 of the preference interview:[^interview]

> confirm

> (comparison style) c

> (free-text parameter) text

Final review, on comparison syntax for non-Python APIs (`startTime[gte]`; Python keeps `start_time__gte`):

> agree

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
[^tb-filterops]: tui-builder sources reference (filter_ops)
