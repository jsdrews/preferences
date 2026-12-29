---
type: Stack Choice
title: bash is the shell
description: bash is the main shell, for scripts and for commands given to me to run; fish is only my interactive shell at home.
tags:
- shell
- bash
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
- id: df-fish
  resource: https://github.com/jsdrews/.dotfiles/blob/58f7d16b41656fa6f70a0ecbd6f03784467a1c90/.config/fish/config.fish
  title: dotfiles fish config
x-pref-topic: shell
x-pref-axis: stack
x-pref-strength: default
x-pref-interview-question: 17
---

# bash is the shell

- Scripts in repos are bash (`#!/bin/bash`).
- Commands given to me to paste use bash syntax (`export VAR=value`), unless I say I'm on my home machine.
- fish is my interactive shell at home only.[^df-fish] Don't assume it anywhere else.

## Recorded answer

Question 17 of the preference interview:[^interview]

> fish is only used at home. bash is the main env and likely will be used in all other scenarios

[^interview]: Preference interview, 2026-12-28
[^df-fish]: dotfiles fish config
