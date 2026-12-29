---
type: Practice
title: Installing developer tools
description: Agents never install anything without my explicit permission. Tools come from my dotfiles (pinned versions into ~/.local/bin), from whatever a shared or managed machine provides, from Nix, or from Docker images — never brew or sudo installs by an agent. I develop on macOS and on Linux (CentOS 7, Rocky 9 and other popular distributions).
tags:
- tooling
- installation
- environments
- linux
- macos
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
- id: df-build
  resource: https://github.com/jsdrews/.dotfiles/blob/58f7d16b41656fa6f70a0ecbd6f03784467a1c90/taskfiles/build.yml
  title: dotfiles taskfiles/build.yml
- id: df-go
  resource: https://github.com/jsdrews/.dotfiles/blob/58f7d16b41656fa6f70a0ecbd6f03784467a1c90/taskfiles/go-darwin.yml
  title: dotfiles taskfiles/go-darwin.yml
x-pref-topic: tool-installation
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 19
---

# Installing developer tools

Tools reach a machine in one of four ways. Work out which one applies before
installing anything:

1. **My dotfiles** (personal machines): a Taskfile task downloads the official
   release with the version pinned in the task (`GO_VERSION`, `NODE_VERSION`,
   `PYTHON_VERSION`) and links it into `~/.local/bin`. Go-based tools use
   `go install …@latest` with `GOBIN=~/.local/bin`.[^df-build][^df-go]
   To add a tool, add a task to the dotfiles.
2. **Provided by the machine** (a shared or managed dev machine): the tool is already
   installed and on `PATH`. Use what's there; ask before assuming a version.
3. **Nix** (some environments).
4. **Docker images** (some environments).

**Agents never install anything without my explicit permission.** I provide
the tools, usually through my dotfiles. If a tool is missing, stop and say
which one is needed and which of the four routes fits; don't `brew install`,
`sudo` install, `go install`, `npm install -g`, `uv tool install` or use a
system package manager on my behalf.

**Project dependencies are not installs.** Adding one to the project being
worked on (`go get`, `npm install <pkg>`, `uv add`) needs no permission, but
report every dependency added. Which dependencies is still decided by
[stick to the stack](./stick-to-the-stack.md).

How a **project** wires its tools (host-installed or containerised) is
[a project's tooling starts simple](./start-simple-with-tooling.md).

## Platforms

- **macOS** (Apple silicon; the dotfiles pin `darwin-arm64`).
- **Linux:** CentOS 7, Rocky 9 and other popular distributions.

Don't assume macOS-only commands (`pbcopy`, BSD `sed -i ''`) or the newest
Linux userland. Prebuilt binaries and new toolchains may not run on CentOS 7
as they do on Rocky 9; check before relying on one.

## Recorded answer

Question 19 of the preference interview:[^interview]

> confirm. I either download and install via the dotfiles or someone else installs and makes available on a dev machine […]. A 3rd and 4th alternative is some envs i use nix and some envs I use docker images. I work on a mac personally but, develop on centos 7 and rocky 9 […]

Follow-up, with question 20:

> Also should note: the agent should never install anything without explicit permission from myself. I will always provide the tools and they will usually go through my dotfiles.

Final review, on project dependencies (option 3: not an install, as long as each is reported):

> 3

[^interview]: Preference interview, 2026-12-28
[^df-build]: dotfiles taskfiles/build.yml
[^df-go]: dotfiles taskfiles/go-darwin.yml
