---
name: kb-use
description: Use the user's knowledge aggregate — one OKF bundle collecting their preferences and project knowledge — or a scoped part of it, as the source of how they work and what they build with. Use at the start of any planning or coding task, when the user says "check the kb", "use my preferences", "only use <bundle>", or names bundles or a bundle path. Arguments scope it — any mix of bundle names and paths to aggregates or single bundles (/skill:kb-use preferences tuilib, /skill:kb-use ~/kb ~/dev/me/foo/kb). Read-only; to change knowledge use prefs-interview or prefs-maintain in the bundle's own repo, and to add or sync bundles use kb-manage.
---

# kb-use

## 1. Work out the scope

Arguments are any number of paths and bundle names, in any order:
`/skill:kb-use`, `/skill:kb-use preferences tuilib`,
`/skill:kb-use ~/kb ~/dev/me/foo/kb`, `/skill:kb-use ~/other-kb preferences`.

- **Each path** is an aggregate or a single bundle; its `index.md` says how to
  use it. A path is an **aggregate** if it has `bundles.yaml`. It's a **bundle**
  if its `index.md` has `okf_version`, or if it's a bundle folder inside an
  aggregate (that folder's `index.md` has no frontmatter; its metadata is in
  `bundle.md`). If it's neither, say so and leave it out.
- **Bundle names** pick folders of the aggregates given, or of `$KB_AGGREGATE`
  when no aggregate path is given. List the bundles available for any unknown
  name, and ask.
- **Nothing given:** the whole aggregate at `$KB_AGGREGATE`. Ask the user if it's unset.

The scope is everything picked, together. State it in one line before using
it ("Using: ~/kb → preferences, tuilib; ~/dev/me/foo/kb").

## 2. Read it

For each aggregate in scope, read its `index.md`; then, for each bundle in
scope, read its root `index.md` and follow it (its **Using this bundle**
section if it has one). Open only the concepts the task needs. Ignore
everything outside the scope.

## 3. Combine and cite

- **Follow each bundle's own combining rules,** stated in its root index. For a
  preferences bundle (axes `practices/`, `stack/`, `infra/`), usually:
  - its `practices/` are the base everywhere;
  - its `stack/` applies unless the user names another stack;
  - its `infra/` applies only to the owner's own projects, or when named;
  - a bundle the user names overrides theirs only on concepts with the same
    `x-pref-topic`.
- **Say what you used:** cite concept paths (`preferences/stack/go.md`), and
  name any override ("company stack for http-server instead of chi").
- **Gaps:** if nothing in scope covers something, say so and ask. When a scope
  is set, don't fill the gap from bundles outside it unless the user says to.
- **Trust:** prefer concepts with a current `verified` (human-reviewed). A
  `status` other than `stable` is not current guidance.

Never edit files in an aggregate: they are copies, rebuilt on every sync.
When the user states a new preference or corrects you, offer to record it
with prefs-interview in their preferences repo (linked from the bundle's
`bundle.md`).
