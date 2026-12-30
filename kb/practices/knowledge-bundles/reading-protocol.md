---
type: Practice
title: Bundles tell agents how to read them
description: A bundle's root index has a 'Using this bundle' reading protocol (read order, grep frontmatter, read big pages by section, code wins, corrections go to sources), and a code repo ships a small skill that finds the right edition for agents in other projects.
tags:
- okf
- knowledge-bundles
- agents
- skills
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
- id: tl-index
  resource: https://github.com/jsdrews/tuilib/blob/48c359d9e651fe305978041b3243bba48e29341c/kb/index.md
  title: tuilib kb/index.md, Using this bundle (add-okf-bundle @ 48c359d)
- id: tl-skill
  resource: https://github.com/jsdrews/tuilib/blob/48c359d9e651fe305978041b3243bba48e29341c/skills/tuilib/SKILL.md
  title: tuilib skills/tuilib/SKILL.md (add-okf-bundle @ 48c359d)
x-pref-topic: kb-reading-protocol
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 70
---

# Bundles tell agents how to read them

- **The root index has a "Using this bundle" section,** the reading protocol:[^tl-index]
  - what to read before writing code, in order: rules, then the page for each
    package used, then the closest example;
  - find things by `grep` over frontmatter rather than reading indexes;
  - read large pages by section (`grep -n '^#'`);
  - when the bundle and the code disagree, the code is right; say which concept was wrong;
  - corrections go to the sources, never to `kb/` ([generated from sources](./generated-from-sources.md)).
- **A code repo ships a small skill** with its bundle that tells agents in
  *other* projects how to find the matching edition and read it
  ([versioned editions](./versioned-editions.md)). Projects copy it into
  `.agents/skills/` (or `.claude/skills/`).[^tl-skill]
- **It works beside an aggregate's `kb-use`:** a bundle reached through an
  aggregate sends agents back to the edition matching their dependency.

tuilib is a worked example (`kb/index.md` and `skills/tuilib/`); the principle
is what to follow, not its file names.

## Recorded answer

Question 70 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview (see log.md)
[^tl-index]: tuilib kb/index.md, Using this bundle (add-okf-bundle @ 48c359d)
[^tl-skill]: tuilib skills/tuilib/SKILL.md (add-okf-bundle @ 48c359d)
