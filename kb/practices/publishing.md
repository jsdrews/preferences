---
type: Practice
title: What the published bundle may say
description: This bundle is public — no references to work or work environments, and private repos are case studies cited without file paths or details of how they're built.
tags:
- privacy
- publishing
- okf
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-29T01:33:22Z'
verified:
  by: human:johnandrews
  at: '2026-12-29T01:36:08Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview (see log.md)
x-pref-topic: publishing
x-pref-axis: practices
x-pref-strength: strong
---

# What the published bundle may say

This bundle is public (GitHub and Pages). Every concept follows these rules;
the [prefs-interview](https://github.com/jsdrews/preferences/tree/main/skills/prefs-interview)
skill applies them by default.

- **No work references.** Nothing about an employer, work machines or work
  environments. Describe platforms neutrally: macOS, and Linux (CentOS 7,
  Rocky 9 and other popular distributions). Redact work mentions in quoted
  answers as `[…]`.
- **Private repos are case studies, not blueprints.** Cite the repo once, at a
  commit, with no file paths. Say what pattern it shows, never its packages,
  endpoints, features or deployment. Use neutral examples (orders, users).
- **No secrets, credentials, emails, hostnames or project IDs,** and no local
  paths: cite GitHub URLs pinned to a commit.
- `personal-notes:` sources name a note; the notes themselves stay private.

## Recorded answer

From the publishing review:[^interview]

> Your work environment -- this needs to be hidden - talk about other envs that i develop in being centos 7, rocky 9 or other popular forms of linux. No references to work envs should be in this. localscene's internals should be hidden a bit better as i dont want people to know how it's built but it is a good case study for my knowledge base.

[^interview]: Preference interview (see log.md)
