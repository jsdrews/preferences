---
name: prefs-use
description: Use one person's coding-preferences bundle, and only it, as the source of how to plan and write code for them — practices, stack and, for their own projects, infra. Use when the user says "use my preferences", "only my preferences", "follow my coding preferences", or invokes /skill:prefs-use (optionally with a path to the bundle). For several bundles or a whole aggregate, use kb-use.
---

# prefs-use

## 1. Find the bundle

Take the first that exists:

1. **A path** given with the request: the bundle root (its `index.md` has
   `okf_version`), or the repo that holds it (use `<repo>/kb`).
2. **The working repo is the preferences repo itself** (it has `kb/index.md`
   with `x-pref-owner`): `./kb`.
3. **An aggregate copy:** the folder in `$KB_AGGREGATE` whose `bundle.md` has
   `x-pref-owner` (if there are several, ask which).
4. **None found:** ask for the path. Don't guess one, and don't fall back to other bundles.

State which copy you're using in one line. A copy in an aggregate is only as
fresh as its last sync (see `synced_at` for it in `bundles.yaml`).

## 2. Use it

Read the bundle's root `index.md` and follow its **Using this bundle** and
**Combining bundles** sections. In short:

- `practices/` apply to everything; `stack/` is the choice of tools and
  libraries; `infra/` applies only to the owner's own projects.
- Open only the concepts the task touches (grep `x-pref-topic` and
  `description:` rather than reading every index).
- Prefer concepts with a current `verified`; weigh `x-pref-strength`.
- Cite concept paths you relied on. If the bundle doesn't cover something, say
  so and ask; this skill uses no other bundle unless the user names one.

## 3. Changes

Read-only. A new preference or a correction goes to the bundle's repo through
`prefs-interview` (asking questions) or `prefs-maintain` (a dictated edit),
never into an aggregate copy.
