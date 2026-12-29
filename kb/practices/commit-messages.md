---
type: Practice
title: Commit messages use Conventional Commits
description: Agents rarely write commit messages; when asked, they use Conventional Commits — type(scope) summary, lower-case, imperative, no trailing period.
tags:
- git
- commits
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
x-pref-topic: commit-messages
x-pref-axis: practices
x-pref-strength: mild
x-pref-interview-question: 32
---

# Commit messages use Conventional Commits

- **Agents rarely write commit messages.** I commit ([I own git](./git-is-mine.md)).
- When asked for one, or for a PR title: `type(scope): summary`, lower-case,
  imperative, no trailing period, e.g.
  `fix(parser): reject empty input`.[^localscene]

## Recorded answer

Question 32 of the preference interview:[^interview]

> sure but agents should rarely write commit messages

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
