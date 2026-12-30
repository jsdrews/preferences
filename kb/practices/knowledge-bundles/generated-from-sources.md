---
type: Practice
title: A code repo's bundle is generated from its sources
description: A code repo's kb/ is generated from the sources it already has (AGENTS.md, glossary, docs, doc comments, examples), never hand-edited and regenerated in the same change; AGENTS.md stays where it is unless it grows too large to read.
tags:
- okf
- knowledge-bundles
- agents
- generation
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-30T01:26:54Z'
verified:
  by: human:johnandrews
  at: '2026-12-30T01:41:02Z'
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

- **`kb/` is generated from the sources the repo already has:** `AGENTS.md`,
  the glossary (`CONTEXT.md`), `docs/`, `README.md`, `CHANGELOG.md`, doc
  comments and `examples/`. A generator script lifts them mechanically (e.g.
  `scripts/kb/generate.py`); hand-written framing lives in one file (e.g.
  `concepts.yaml`).
- **Extracted and authored concepts are told apart** by `generated.by`: the
  generator, or the agent that wrote the prose.
- **Never edit `kb/` by hand** (except `kb/log.md`). A change to any source
  regenerates the bundle in the same change; CI fails a stale bundle
  (`generate --check`).
- **`AGENTS.md` stays where it is.** Don't propose moving its contents. Only
  when it has grown too large to read in one go, split its rules into one file
  per rule (e.g. `.agents/rules/`, with stable numbers) and leave `AGENTS.md`
  as a short pointer to `kb/index.md`. tuilib did this because its `AGENTS.md`
  had passed 2,000 lines.[^tl-agents]

**Follow the principle, not one repo's layout.** tuilib is a worked example
(it generates its bundle with `scripts/kb/generate.py`[^tl-generate]); its file
names and its `.agents/` split come from its size and aren't requirements.

This is [derived data](../architecture/derived-data.md) and
[docs follow the code](../docs-follow-code.md) applied to knowledge bundles.

## Recorded answer

Question 65 of the preference interview (from tuilib's `add-okf-bundle` branch):[^interview]

> confirm -- tuilib's kb practices were updated to also read from the .agents/ dir

[^interview]: Preference interview (see log.md)
[^tl-agents]: tuilib AGENTS.md (add-okf-bundle @ 48c359d)
[^tl-generate]: tuilib scripts/kb/generate.py (add-okf-bundle @ 48c359d)
