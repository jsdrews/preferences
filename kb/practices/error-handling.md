---
type: Practice
title: Validate at the boundaries, trust the inside
description: Validate input at system boundaries, trust internal calls, fix root causes rather than guarding symptoms, and never fail silently — return partial data and the error together.
tags:
- errors
- validation
- code-style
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
- id: tb-agents
  resource: https://github.com/jsdrews/tui-builder/blob/4a8790d98d3cc19e9a7724644f683bd226dac3a5/AGENTS.md
  title: tui-builder AGENTS.md
- id: pstack
  resource: https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack
  title: pstack skills (cursor/plugins)
x-pref-topic: error-handling
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 31
---

# Validate at the boundaries, trust the inside

- **Validate at boundaries:** CLI arguments, config, network input, external APIs.
- **Trust internal calls.** No defensive checks for situations that can't happen.[^tb-agents]
- **Fix the root cause.** A guard is a fix only when the state it handles is legitimate.[^pstack]
- **Never fail silently.** When part of an operation fails, return what
  succeeded *and* the error, so the user sees both (tui-builder's `merge` with
  `on_error: skip`).[^tb-agents]

## Recorded answer

Question 31 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^tb-agents]: tui-builder AGENTS.md
[^pstack]: pstack skills (cursor/plugins)
