---
name: kb-use
description: Use John's knowledge aggregate — one OKF bundle collecting his preferences and project knowledge — as the source of how he works and what he builds with. Use at the start of any planning or coding task for him, when he says "check the kb", "use my preferences", or names a bundle ("use the team's stack"). Read-only; to change knowledge use prefs-interview or prefs-maintain in the bundle's own repo, and to add or sync bundles use kb-manage.
---

# kb-use

The aggregate is at `$KB_AGGREGATE` (ask John if it's unset).

1. **Read `$KB_AGGREGATE/index.md`.** It lists the bundles and how to use them.
2. **Open the root index of each relevant bundle,** then only the concepts the
   task needs. Don't read whole bundles.
3. **Follow each bundle's own combining rules.** For John's preferences
   bundle:
   - its `practices/` are the base everywhere;
   - its `stack/` applies unless he names another stack;
   - its `infra/` applies only to his own projects or when named;
   - a bundle he names overrides his only on concepts with the same
     `x-pref-topic`.
4. **Say what you used:** cite concept paths (`preferences/stack/go.md`), and
   name any override ("company stack for http-server instead of chi").
5. **Gaps:** if no bundle covers something, say so and ask; don't guess.
6. **Trust:** prefer concepts with a current `verified` (human-reviewed) over
   unverified ones. A `status` other than `stable` is not current guidance.

Never edit files in the aggregate: they are copies, rebuilt on every sync.
When John states a new preference or corrects you, offer to record it with
prefs-interview in his preferences repo.
