---
name: prefs-interview
description: Add or update John's coding preferences by interviewing him one question at a time and recording each answer as a concept in the preferences bundle (jsdrews/preferences, kb/). Use when he says "interview me", "add a preference", "remember that I prefer…", "update my preferences", or corrects an agent in a way that should stick. Not for aggregates (use kb-manage) or for dictated edits with no questions (use prefs-maintain).
---

# prefs-interview

Turns John's answers into verified concepts in this repo's `kb/`. Run from
the repo root. Mechanics (tasks, verification rules) are in
[prefs-maintain](../prefs-maintain/SKILL.md); read it first.

## Before asking

1. Read `kb/index.md`: the axes, layering rules and topic list.
2. Find the concepts the topic touches. An existing concept is updated, not duplicated.
3. Gather evidence: his repos, dotfiles, notes. Read committed files only
   (`git show HEAD:<path>`), and only paths he names.

## Asking

- **One question at a time.** He answers `confirm`, `change` or `n/a`, plus detail.
- **Propose from evidence**, then ask him to confirm it. Name the evidence, and
  say which parts are your own inference.
- **Open questions for strong opinions** that have no evidence. Don't put words in his mouth.
- **Never assume.** If an answer is ambiguous, or doesn't pick between offered
  options, ask again before writing. If it contradicts the evidence or an
  earlier answer, say so.
- Keep each message short.

## Recording each answer

1. Pick the axis:
   - `practices/`: how he works, anywhere;
   - `stack/`: tools and libraries;
   - `infra/`: only his own projects.

   One answer can split across axes.
2. `task kb:new -- <axis>/<name> --title … --topic … --strength …`, or edit the
   existing concept. The topic key must be new, plain and reusable by other bundles.
3. Body: rules an agent can follow, then **Why** if he gave one, then
   `## Recorded answer` with his words verbatim and `x-pref-interview-question` set.
4. Cite sources as GitHub URLs pinned to a commit. Never use a local path.

## Privacy (the bundle is public)

- **No work references.** Nothing about his employer, work machines or
  environments. Describe platforms neutrally (macOS; CentOS 7, Rocky 9 and other
  popular Linux distributions). Redact work mentions in quotes as `[…]`.
- **Private repos are case studies, not blueprints.** Cite the repo once at a
  commit with no file paths. Describe the pattern it shows, never its packages,
  endpoints, features or deployment. Use neutral examples (orders, users).
- No secrets, emails, hostnames or project IDs.

## Finishing

1. `task kb:update`.
2. Read back each new or changed concept as one line. He confirms or corrects.
3. `task kb:verify -- <paths>` for the ones he confirmed.
4. `task kb:log -- "**Interview**: …"` saying what was added or changed.
5. Stop. He commits.
