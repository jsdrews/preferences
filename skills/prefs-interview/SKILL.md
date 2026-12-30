---
name: prefs-interview
description: Add or update the user's coding preferences by interviewing them one question at a time and recording each answer as a concept in their preferences bundle (the repo's kb/). Use when the user says "interview me", "add a preference", "remember that I prefer…", "update my preferences", or corrects an agent in a way that should stick. Not for aggregates (use kb-manage) or for dictated edits with no questions (use prefs-maintain).
---

# prefs-interview

Turns the user's answers into verified concepts in this repo's `kb/`. Run from
the repo root. Mechanics (tasks, verification rules) are in
[prefs-maintain](../prefs-maintain/SKILL.md); read it first.

## Before asking

1. Read `kb/index.md`: the axes, layering rules and topic list.
2. Find the concepts the topic touches. An existing concept is updated, not duplicated.
3. Gather evidence: their repos, dotfiles, notes. Read committed files only
   (`git show HEAD:<path>`), and only paths the user names.

## Asking

- **One question at a time.** The user answers `confirm`, `change` or `n/a`, plus detail.
- **Propose from evidence**, then ask the user to confirm it. Name the evidence, and
  say which parts are your own inference.
- **Open questions for strong opinions** that have no evidence. Don't put words in their mouth.
- **Never assume.** If an answer is ambiguous, or doesn't pick between offered
  options, ask again before writing. If it contradicts the evidence or an
  earlier answer, say so.
- Keep each message short.

## Recording each answer

1. Pick the axis:
   - `practices/`: how they work, anywhere;
   - `stack/`: tools and libraries;
   - `infra/`: only their own projects.

   One answer can split across axes.
2. `task kb:new -- <axis>/<name> --title … --topic … --strength …`, or edit the
   existing concept. The topic key must be new, plain and reusable by other bundles.
3. Body: rules an agent can follow, then **Why** if the user gave one, then
   `## Recorded answer` with their words verbatim and `x-pref-interview-question` set.
4. Cite sources as GitHub URLs pinned to a commit. Never use a local path.

## Privacy

A bundle may be published. Before writing anything:

- **Follow the bundle's own publishing rules**: the concept with
  `x-pref-topic: publishing`, if it has one. They win over the defaults below.
- **Defaults:** no secrets, credentials, emails, hostnames or project IDs; no
  local paths (cite GitHub URLs pinned to a commit). For a private repo, cite it
  once at a commit with no file paths, and describe the pattern it shows rather
  than how it's built. Redact anything the user asks to keep out of quotes as `[…]`.

## Finishing

1. `task kb:update`.
2. `task kb:log -- "**Interview**: …"` saying what was added or changed.
3. Read back each new or changed concept as one line. The user confirms or corrects.
4. `task kb:verify -- <paths>` for the ones the user confirmed, and
   `task kb:log -- "**Verified**: …"`.
5. Stop. The user commits.
