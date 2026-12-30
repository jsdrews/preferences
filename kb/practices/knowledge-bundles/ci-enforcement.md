---
type: Practice
title: CI enforces the bundle, and the rule is code
description: One task (kb:ci) checks the bundle locally and in CI; the check is required on main through a ruleset kept in the repo and applied by a task; the release job earns the check instead of bypassing it.
tags:
- okf
- knowledge-bundles
- ci
- github
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-30T01:26:54Z'
verified:
  by: human:johnandrews
  at: '2026-12-30T01:41:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview (see log.md)
- id: tl-ci
  resource: https://github.com/jsdrews/tuilib/blob/48c359d9e651fe305978041b3243bba48e29341c/.github/workflows/ci.yml
  title: tuilib ci.yml (add-okf-bundle @ 48c359d)
- id: tl-ruleset
  resource: https://github.com/jsdrews/tuilib/blob/48c359d9e651fe305978041b3243bba48e29341c/.github/rulesets/main.json
  title: tuilib .github/rulesets/main.json (add-okf-bundle @ 48c359d)
x-pref-topic: kb-ci-enforcement
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 66
---

# CI enforces the bundle, and the rule is code

- **One task, `task kb:ci`,** fails when the bundle is stale, has broken links
  or false claims, or isn't valid OKF. CI runs the same task a person runs
  ([Taskfile entrypoint](../taskfile-entrypoint.md)).[^tl-ci]
- **The `kb` check is required on `main`** through a GitHub ruleset kept in the
  repo (`.github/rulesets/main.json`) and applied by a task (`task gh:ruleset`),
  not set by hand in the settings.[^tl-ruleset]
- **Automation earns the check rather than bypassing it:** the release job runs
  `kb:ci` on its own commit, marks it, then fast-forwards `main`.[^tl-ci]

tuilib is a worked example (its `kb` job, ruleset and release job); the
principle is what to follow, not its file names.

## Recorded answer

Question 66 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview (see log.md)
[^tl-ci]: tuilib ci.yml (add-okf-bundle @ 48c359d)
[^tl-ruleset]: tuilib .github/rulesets/main.json (add-okf-bundle @ 48c359d)
