---
type: Practice
title: Writes are idempotent and retries deliberate
description: Any retryable write is idempotent (upserts, stable source-derived keys, jobs that converge after a crash); retries are bounded, backed off and only for errors that may succeed again; suspicious input keeps the old state instead of overwriting it.
tags:
- architecture
- data-intensive
- idempotency
- reliability
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T22:07:25Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: ddia
  resource: https://dataintensive.net/
  title: Martin Kleppmann, Designing Data-Intensive Applications
- id: tb-sources
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/docs/reference/sources.md
  title: tui-builder sources reference (retry)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: idempotency
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 43
---

# Writes are idempotent and retries deliberate

- **Retryable writes are idempotent:**[^ddia] upserts (`ON CONFLICT`, `MERGE`),
  stable keys derived from the source (e.g. the source record's URL), and jobs
  that converge to the same end state after a crash or re-run.[^localscene]
- **Retries are deliberate:** bounded, with backoff, and only for errors that
  may succeed again (timeouts, 5xx), never for refusals (a 400 or 422).[^tb-sources]
- **Suspicious input keeps the old state.** When new data looks wrong, change
  nothing rather than overwrite (localscene: a fetch whose content
  shrinks drastically fails and changes nothing).[^localscene]

## Recorded answer

Question 43 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^ddia]: Martin Kleppmann, Designing Data-Intensive Applications
[^localscene]: localscene (private case-study project)
[^tb-sources]: tui-builder sources reference (retry)
