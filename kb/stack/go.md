---
type: Stack Choice
title: Go is the default language
description: Go, on the latest stable release, is the default for CLIs, TUIs, services and developer tooling.
tags:
- go
- language
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T20:39:30Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:58:00Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: tb-gomod
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/go.mod
  title: tui-builder go.mod
x-pref-topic: primary-language
x-pref-axis: stack
x-pref-strength: strong
x-pref-interview-question: 1
---

# Go is the default language

- Default language for CLIs, TUIs, services and developer tooling.
- Use the latest stable Go release. Existing repos on Go 1.25 are behind, not pinned on purpose.
- Format with `gofmt` and `goimports` (*to confirm in the workstation questions*).

**Evidence:** tui-builder, tuilib and localscene are all Go.[^tb-gomod]

## Recorded answer

Question 1 of the preference interview:[^interview]

> confirm. go version can be latest but, i think i havent updated and that's why we are on version 1.25

[^interview]: Preference interview, 2026-12-28
[^tb-gomod]: tui-builder go.mod
