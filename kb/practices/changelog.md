---
type: Practice
title: Every consumer-visible change goes in the changelog
description: Record consumer-visible changes in CHANGELOG.md under Unreleased in the same change; breaking entries carry a before/after migration; Go renames use //go:fix inline; release tooling picks the version.
tags:
- changelog
- releases
- versioning
- go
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
- id: tl-agents
  resource: https://github.com/jsdrews/tuilib/blob/1d8a223b06e955ae7bc8f3f9693088763ccc971c/AGENTS.md
  title: tuilib AGENTS.md (rule 37)
- id: tl-changelog
  resource: https://github.com/jsdrews/tuilib/blob/1d8a223b06e955ae7bc8f3f9693088763ccc971c/CHANGELOG.md
  title: tuilib CHANGELOG.md
x-pref-topic: changelog
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 25
---

# Every consumer-visible change goes in the changelog

- Add an entry to `CHANGELOG.md` under `## Unreleased` **in the same change**.[^tl-agents]
- Sections: Breaking, Deprecated, Added, Changed, Fixed.[^tl-changelog]
- **Breaking** entries get their own heading and a **Migration:** note with before/after code.
- In Go, deprecate a rename with `//go:fix inline` so `go fix ./...` migrates callers.
- **Never write a version heading.** The release job picks the version from the entries.

## Recorded answer

Question 25 of the preference interview:[^interview]

> confirm. This is useful

[^interview]: Preference interview, 2026-12-28
[^tl-agents]: tuilib AGENTS.md (rule 37)
[^tl-changelog]: tuilib CHANGELOG.md
