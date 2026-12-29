---
type: Stack Choice
title: Formatters per language
description: Code is auto-formatted with gofmt + goimports (Go), ruff for imports and formatting (Python), prettier (JS/TS), stylua (Lua) and clang-format (C/C++); agents format the same way and add no other formatters without asking.
tags:
- formatting
- go
- python
- typescript
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:22:41Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:58:00Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: df-conform
  resource: https://github.com/jsdrews/.dotfiles/blob/58f7d16b41656fa6f70a0ecbd6f03784467a1c90/.config/nvim/lua/plugins/lsp-auto-format.lua
  title: dotfiles conform.nvim formatter config
x-pref-topic: formatting
x-pref-axis: stack
x-pref-strength: default
x-pref-interview-question: 18
---

# Formatters per language

| Language | Formatter |
|---|---|
| Go | `gofmt`, then `goimports` |
| Python | `ruff check --select I --fix` (import sorting), then `ruff format`; run with uv (`uv run ruff …` or `uvx ruff …`) |
| JavaScript / TypeScript | `prettier` (`prettierd` in the editor) |
| Lua | `stylua` |
| C / C++ | `clang-format` |

- Format before handing code back, the same way the editor would on save.
- Don't introduce other formatters (gofumpt, Biome, …) without asking.
- A project's own formatter config wins over this list.

ruff replaces both isort and black. The editor config still runs `isort` and
`black`,[^df-conform] so the dotfiles lag this preference.

## Recorded answer

Question 18 of the preference interview:[^interview]

> confirm but for python i should be using ruff for formatting

Final review, on import sorting:

> we can replace with ruff

[^interview]: Preference interview, 2026-12-28
[^df-conform]: dotfiles conform.nvim formatter config
