---
type: Practice
title: Prove tests and checks can fail
description: A test or check is only trusted once it's been shown to pass on correct code and fail on broken code — mutants break one thing in a temporary copy and each must be caught, against a passing baseline, through a task.
tags:
- testing
- verification
- mutation-testing
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-30T00:48:40Z'
verified:
  by: human:johnandrews
  at: '2026-12-30T00:54:05Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview (see log.md)
- id: tl-mutants
  resource: https://github.com/jsdrews/tuilib/blob/48c359d9e651fe305978041b3243bba48e29341c/scripts/kb/mutants
  title: tuilib scripts/kb/mutants (add-okf-bundle @ 48c359d)
- id: pstack
  resource: https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack
  title: pstack skills (cursor/plugins), correct skill
x-pref-topic: test-the-tests
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 69
---

# Prove tests and checks can fail

**Testing the tests.** A test or check is trusted only once it has been shown
to **pass on correct code and fail on broken code**. One that has never failed
proves nothing.

- **Mutants:** each breaks one thing in a *temporary copy* of the repo (an API
  renamed, a doc typo, a stale bundle, a broken link), and the check that
  targets it must fail with the expected message.[^tl-mutants]
- **Four outcomes:** CAUGHT (failed as expected), MISSED (still passed), WRONG
  (failed for another reason), STALE (the mutation no longer matches; update
  the mutant). Anything but CAUGHT fails the run.
- **The unbroken baseline must pass first**, or a catch means nothing. The
  working tree is never edited.
- **Run through a task** (`task kb:mutants`, one mutant by name for speed).
- **For any check:** tests, linters, boundary checks, type-checked docs, bundle
  checks. Where a check encodes a lesson, prove it fails on the real past
  mistake it was written for.[^pstack]

Part of the [testing strategy](./testing-strategy.md).

## Recorded answer

Question 69 of the preference interview:[^interview]

> confirm - this is a testing philosophy as well -- prove tests can fail and pass to validate them. like you said: Testing the tests

[^interview]: Preference interview (see log.md)
[^tl-mutants]: tuilib scripts/kb/mutants (add-okf-bundle @ 48c359d)
[^pstack]: pstack skills (cursor/plugins), correct skill
