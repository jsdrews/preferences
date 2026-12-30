---
type: Practice
title: Bundle claims are checked against the code
description: 'Beyond the OKF validator, a code repo''s bundle is checked against the code: every name it uses exists, the pin is the newest tag, docs code blocks type-check against the current API, and the shipped skill can''t cite what the bundle lacks.'
tags:
- okf
- knowledge-bundles
- testing
- docs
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
- id: tl-check
  resource: https://github.com/jsdrews/tuilib/blob/48c359d9e651fe305978041b3243bba48e29341c/scripts/kb/check.py
  title: tuilib scripts/kb/check.py (add-okf-bundle @ 48c359d)
- id: tl-snippets
  resource: https://github.com/jsdrews/tuilib/tree/48c359d9e651fe305978041b3243bba48e29341c/internal/docsnippets
  title: tuilib internal/docsnippets (add-okf-bundle @ 48c359d)
x-pref-topic: kb-claim-checks
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 68
---

# Bundle claims are checked against the code

The official validator checks the format. A code repo's bundle is also checked
against the code:[^tl-check]

- **Every name it uses exists** (package paths such as `pkg/…`). Design
  documents and the changelog are exempt: they describe proposals and history.
- **The pin is the newest release tag** ([versioned editions](./versioned-editions.md)).
- **Docs code compiles.** Code blocks in the repo's docs and agent files
  (`docs/`, `README.md`, `AGENTS.md`, and `.agents/` if there is one)
  type-check against the current API. Excerpts share a skeleton file for
  undeclared names; a block meant not to compile is marked
  `<!-- snippet: skip — why -->` (e.g. tuilib's `internal/docsnippets`).[^tl-snippets]
- **The shipped skill and the bundle can't drift:** the check fails when the
  skill cites a section or directory the bundle no longer has.

Each of these checks is itself [proven able to fail](../prove-checks-can-fail.md).
tuilib is a worked example (`scripts/kb/check.py`); follow the checks, not its
file layout.

## Recorded answer

Question 68 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview (see log.md)
[^tl-check]: tuilib scripts/kb/check.py (add-okf-bundle @ 48c359d)
[^tl-snippets]: tuilib internal/docsnippets (add-okf-bundle @ 48c359d)
