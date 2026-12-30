# Knowledge bundles

How code repos build, check, version and ship their knowledge bundles.

<!-- kb:index -->
- [A code repo's bundle is generated from its sources](./generated-from-sources.md) - A code repo's kb/ is generated from the repo's own sources — agent-written rules and notes in .agents/, the glossary, docs, doc comments, examples — never hand-edited, regenerated in the same change, with a short AGENTS.md that points agents at it.
- [Bundle claims are checked against the code](./claims-checked-against-code.md) - Beyond the OKF validator, a code repo's bundle is checked against the code: every name it uses exists, the pin is the newest tag, docs code blocks type-check against the current API, and the shipped skill can't cite what the bundle lacks.
- [Bundles are versioned editions shipped with the code](./versioned-editions.md) - Source links are pinned to the release tag (re-pinned by the release job, without disturbing reviews); the bundle ships inside the package so a project reads the edition matching its dependency, and the bundle tells agents to check that.
- [Bundles tell agents how to read them](./reading-protocol.md) - A bundle's root index has a 'Using this bundle' reading protocol (read order, grep frontmatter, read big pages by section, code wins, corrections go to sources), and a code repo ships a small skill that finds the right edition for agents in other projects.
- [CI enforces the bundle, and the rule is code](./ci-enforcement.md) - One task (kb:ci) checks the bundle locally and in CI; the check is required on main through a ruleset kept in the repo and applied by a task; the release job earns the check instead of bypassing it.
<!-- /kb:index -->
