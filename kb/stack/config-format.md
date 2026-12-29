---
type: Stack Choice
title: YAML for configs people write
description: Configuration that people write is YAML, parsed in Go with gopkg.in/yaml.v3.
tags:
- config
- yaml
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
- id: tb-agents
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/AGENTS.md
  title: tui-builder AGENTS.md
x-pref-topic: config-format
x-pref-axis: stack
x-pref-strength: default
x-pref-interview-question: 4
---

# YAML for configs people write

- YAML over TOML or JSON for configuration humans write.
- In Go, parse with `gopkg.in/yaml.v3`.

**Evidence:** tui-builder's entire interface is YAML; tuilib's user config is YAML.[^tb-agents]

## Recorded answer

Question 4 of the preference interview:[^interview]

> confirmed

[^interview]: Preference interview, 2026-12-28
[^tb-agents]: tui-builder AGENTS.md
