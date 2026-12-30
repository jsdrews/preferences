---
type: Practice
title: A code repo's bundle is generated from its sources
description: A code repo's kb/ is generated from the repo's own sources — agent-written rules and notes in .agents/, the glossary, docs, doc comments, examples — never hand-edited, regenerated in the same change, with a short AGENTS.md that points agents at it.
tags:
- okf
- knowledge-bundles
- agents
- generation
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-30T00:38:49Z'
verified:
  by: human:johnandrews
  at: '2026-12-30T00:54:05Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview (see log.md)
- id: tl-agents
  resource: https://github.com/jsdrews/tuilib/blob/48c359d9e651fe305978041b3243bba48e29341c/AGENTS.md
  title: tuilib AGENTS.md (add-okf-bundle @ 48c359d)
- id: tl-generate
  resource: https://github.com/jsdrews/tuilib/blob/48c359d9e651fe305978041b3243bba48e29341c/scripts/kb/generate.py
  title: tuilib scripts/kb/generate.py (add-okf-bundle @ 48c359d)
x-pref-topic: kb-generation
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 65
---

# A code repo's bundle is generated from its sources

- **Agent-written knowledge lives in `.agents/`:** one file per rule in
  `.agents/rules/`, with stable numbers cited as "rule N" across the code, plus
  anti-patterns and agent notes (where to look, cheat sheets). Agents add or
  change a rule there when they learn something an agent must not get wrong again.[^tl-agents]
- **`kb/` is generated from the repo's sources:** `.agents/`, the glossary
  (`CONTEXT.md`), `docs/`, `README.md`, `CHANGELOG.md`, doc comments and
  `examples/`. A generator in `scripts/kb/` lifts them mechanically; hand-written
  framing lives in one file (`concepts.yaml`).[^tl-generate]
- **Extracted and authored concepts are told apart** by `generated.by`: the
  generator, or the agent that wrote the prose.
- **Never edit `kb/` by hand** (except `kb/log.md`). A change to any source
  regenerates the bundle in the same change; CI fails a stale bundle
  (`generate --check`).
- **`AGENTS.md` stays short:** it sends agents to `kb/index.md` and names only
  the few rules almost every task needs.[^tl-agents]

This is [derived data](../architecture/derived-data.md) and
[docs follow the code](../docs-follow-code.md) applied to knowledge bundles.

## Recorded answer

Question 65 of the preference interview (from tuilib's `add-okf-bundle` branch):[^interview]

> confirm -- tuilib's kb practices were updated to also read from the .agents/ dir

[^interview]: Preference interview (see log.md)
[^tl-agents]: tuilib AGENTS.md (add-okf-bundle @ 48c359d)
[^tl-generate]: tuilib scripts/kb/generate.py (add-okf-bundle @ 48c359d)
