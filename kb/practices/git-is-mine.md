---
type: Practice
title: I own git
description: Agents never stage, commit or push unless I ask, and never run destructive or shared-state git operations without asking; read-only git is always fine.
tags:
- git
- agents
- autonomy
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
x-pref-topic: git-operations
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 21
---

# I own git

- **Never `git add`, `git commit` or `git push`** unless I explicitly ask. I own
  the staging set, commit boundaries and push timing.[^tb-agents]
- **Read-only git is always fine:** `status`, `diff`, `log`, `show`, `blame`.
- **Ask first** before anything destructive or shared: `reset --hard`,
  `checkout -- <file>` / `restore`, `clean`, `branch -D`, `rebase`, `stash drop`,
  force-push, or deleting untracked files.

## Recorded answer

Question 21 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^tb-agents]: tui-builder AGENTS.md
