---
okf_version: "0.3"
title: John Andrews — coding preferences
description: How I work (practices), what I build with (stack) and where my projects run (infra). Read before planning or writing code for me; combine with company, team or project preference bundles per axis.
x-pref-owner: "human:johnandrews"
---

# John Andrews — coding preferences

A preference bundle with three axes. Each can be combined with another owner's
bundle (company, team, project) that uses the same axis names.

- **practices/**: how work is done. Independent of environment.
- **stack/**: which languages, libraries and tools to use. A default wherever I choose the tools.
- **infra/**: where and how my projects run. Only applies when selected.

## Using this bundle

**Before planning or writing code**, read in this order and nothing more:

1. The [practices](./practices/index.md) index, then the concepts whose line
   touches the task. Practices apply almost everywhere.
2. The [stack](./stack/index.md) concepts for the languages and tools involved.
3. [infra](./infra/index.md) only when the work is in my own projects.

**Find things by grep, not by reading every index.** Frontmatter is one line
per field:

```sh
grep -rl '^x-pref-topic: http-server' .
grep -rli '^description:.*logging' .
grep -rl '^x-pref-strength: strong' practices
```

**Trust.** Prefer concepts with a current `verified` stamp. `status: draft`
means not yet reviewed. `x-pref-strength` (`strong`, `default`, `mild`) says
how firmly a preference holds.

**Cite** the concept paths you used. **Corrections** go to this bundle's repo
(github.com/jsdrews/preferences) through its `prefs-interview` or
`prefs-maintain` skills, never to a copy of it.

## Combining bundles (layering)

1. **This bundle is the base.** Its `practices/` apply almost everywhere. Its
   `stack/` applies to my projects and to any project that doesn't override it.
2. **Bundles named in a prompt override this one only where they overlap.**
   Two concepts overlap when they share an `x-pref-topic`. "Use the company's
   stack" replaces my HTTP-server choice if the company bundle has an
   `http-server` concept; my other topics stay.
3. **Later-named bundles win** over earlier ones where they overlap each other.
4. **`infra/` is specific to my projects.** It applies in my own repos, or when
   a prompt names this bundle for infra. It is never a default elsewhere.
5. **Report overrides and gaps.** Say which bundle each overriding choice came
   from. If no bundle covers a topic, say so and ask instead of guessing.

Other preference bundles should use the same axes (`practices/`, `stack/`,
`infra/`), declare `x-pref-owner` in their root index, and reuse these topic
keys where they mean the same thing:

<!-- kb:topics -->
- `agent-autonomy` (practices)
- `api-auth` (practices)
- `api-batch-writes` (practices)
- `api-casing` (practices)
- `api-codegen` (stack)
- `api-data-formats` (practices)
- `api-design` (practices)
- `api-errors` (practices)
- `api-filtering` (practices)
- `api-limits` (practices)
- `api-pagination` (practices)
- `api-resources` (practices)
- `api-writes` (practices)
- `bounded-contexts` (practices)
- `change-planning` (practices)
- `changelog` (practices)
- `cli-framework` (stack)
- `code-comments` (practices)
- `commit-messages` (practices)
- `concurrency-model` (practices)
- `config-format` (stack)
- `consistency-model` (practices)
- `cqrs` (practices)
- `database-choice` (practices)
- `database-conventions` (stack)
- `dependency-direction` (practices)
- `dependency-policy` (practices)
- `deployment` (infra)
- `derived-data` (practices)
- `dev-tool-installation` (practices)
- `documentation` (practices)
- `domain-model` (practices)
- `domain-vocabulary` (practices)
- `error-handling` (practices)
- `event-sourcing` (practices)
- `formatting` (stack)
- `git-operations` (practices)
- `go-concurrency` (practices)
- `go-errors` (practices)
- `go-generics` (practices)
- `go-interfaces` (practices)
- `go-project-layout` (practices)
- `go-testing` (practices)
- `http-server` (stack)
- `idempotency` (practices)
- `kb-ci-enforcement` (practices)
- `kb-claim-checks` (practices)
- `kb-generation` (practices)
- `kb-reading-protocol` (practices)
- `kb-versioning` (practices)
- `knowledge-bundles` (practices)
- `local-env` (stack)
- `logging` (practices)
- `messaging` (stack)
- `primary-language` (stack)
- `project-scaffolding` (practices)
- `publishing` (practices)
- `python-tooling` (stack)
- `schema-evolution` (practices)
- `schema-migrations` (practices)
- `secrets-handling` (practices)
- `service-communication` (practices)
- `shell` (stack)
- `solid` (practices)
- `stack-adherence` (practices)
- `task-runner` (practices)
- `test-the-tests` (practices)
- `testing-strategy` (practices)
- `time-handling` (practices)
- `tool-installation` (practices)
- `tui-framework` (stack)
- `use-case-layer` (practices)
- `verification-tooling` (stack)
- `web-frontend` (stack)
- `writing-style` (practices)
<!-- /kb:topics -->

**Sources.** Citations point at GitHub, pinned to a commit. localscene and
test-graph-dbs are private: their links identify the evidence but may not open
for every reader. `personal-notes:` sources are my own notes, not published.

**Reading a concept.** `x-pref-strength` is `strong`, `default` or `mild`.
Every concept was reviewed and verified by me on 2026-12-28 (`verified: human:johnandrews`). A later edit that changes a concept's meaning updates `generated.at`, which makes that review no longer current until I confirm again.

<!-- kb:index -->
- [Infra](./infra/index.md) - Where my own projects run. Only applies when this bundle is selected for infra.
- [Practices](./practices/index.md) - How work is done. Independent of environment.
- [Stack](./stack/index.md) - Languages, libraries and tools. Defaults wherever I choose the tools.
<!-- /kb:index -->
