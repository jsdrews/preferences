---
type: Stack Choice
title: direnv for local environment
description: Local environment variables and secrets are loaded with direnv from a gitignored .envrc, with a committed .envrc.template.
tags:
- env
- direnv
- secrets
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:13:51Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:58:00Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: ht-env
  resource: https://github.com/jsdrews/http-api-template/blob/a8c06a640266b5dc099366fdbee3e4911525ac3f/%7B%7Bcookiecutter.project_name%7D%7D/.envrc.template
  title: http-api-template .envrc.template
x-pref-topic: local-env
x-pref-axis: stack
x-pref-strength: default
x-pref-interview-question: 12
---

# direnv for local environment

- `.envrc`: real values, gitignored.
- `.envrc.template`: committed, variable names with placeholders.
- The rule behind this is [secrets stay out of the repo](../practices/secrets-stay-out-of-the-repo.md).

**Evidence:** http-api-template's `.envrc.template`.[^ht-env]

## Recorded answer

Question 12 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^ht-env]: http-api-template .envrc.template
