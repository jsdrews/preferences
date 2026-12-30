---
type: Practice
title: Bundles are versioned editions shipped with the code
description: Source links are pinned to the release tag (re-pinned by the release job, without disturbing reviews); the bundle ships inside the package so a project reads the edition matching its dependency, and the bundle tells agents to check that.
tags:
- okf
- knowledge-bundles
- versioning
- releases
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
- id: tl-generate
  resource: https://github.com/jsdrews/tuilib/blob/48c359d9e651fe305978041b3243bba48e29341c/scripts/kb/generate.py
  title: tuilib scripts/kb/generate.py (add-okf-bundle @ 48c359d)
- id: tl-index
  resource: https://github.com/jsdrews/tuilib/blob/48c359d9e651fe305978041b3243bba48e29341c/kb/index.md
  title: tuilib kb/index.md, Using this bundle (add-okf-bundle @ 48c359d)
x-pref-topic: kb-versioning
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 67
---

# Bundles are versioned editions shipped with the code

- **Pin source links to the release tag, not a commit.** A committed bundle
  can't name the commit that contains it. The pin is recorded on the root index
  (`x-<repo>-version`), and the release job re-pins to the new tag in the
  release commit.[^tl-generate]
- **A re-pin is not a meaningful change:** `generated.at` and `verified` carry over.
- **Ship the bundle inside the package or module,** so a project reads the
  edition that matches its dependency (Go:
  `$(go list -m -f '{{.Dir}}' <module>)/kb`).
- **The bundle tells agents to check the edition:** a copy reached another way
  (an aggregate, a clone of `main`) compares its pinned version with the
  project's dependency and switches if they differ.[^tl-index]

tuilib is a worked example (`x-tuilib-version`, re-pinned by its release job);
the principle is what to follow, not its file names.

## Recorded answer

Question 67 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview (see log.md)
[^tl-generate]: tuilib scripts/kb/generate.py (add-okf-bundle @ 48c359d)
[^tl-index]: tuilib kb/index.md, Using this bundle (add-okf-bundle @ 48c359d)
