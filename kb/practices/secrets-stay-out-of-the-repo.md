---
type: Practice
title: Secrets stay out of the repo and out of output
description: Real secret values live only in a gitignored local env file; agents never commit it, print it, or put secrets in code or config.
tags:
- secrets
- security
- env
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
x-pref-topic: secrets-handling
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 12
---

# Secrets stay out of the repo and out of output

- Real values live in a gitignored local file; a committed template lists the variable names with placeholders.
- Agents never commit the secrets file, never print its contents, and never write secrets into code, config or logs.
- The tool used locally is [direnv](../stack/direnv.md).

**Applies when:** always.

**Evidence:** localscene's agent instructions.[^localscene]

## Recorded answer

Question 12 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
