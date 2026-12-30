# Update Log

## 2026-12-29
- **Changed**: practices/knowledge-bundles/ no longer reads as a tuilib template. generated-from-sources: the bundle is built from the sources a repo already has; AGENTS.md stays where it is unless it grows too large to read (tuilib's .agents/ split came from its 2,000-line AGENTS.md). claims-checked-against-code: .agents/ only if the repo has one. All five concepts name tuilib as a worked example, not a layout to copy. Awaiting re-verification.
- **Interview**: Questions 65–70 from tuilib's kb practices (add-okf-bundle @ 48c359d): added practices/knowledge-bundles/ (generated from sources, CI enforcement, versioned editions, claims checked against code, reading protocol) and practices/prove-checks-can-fail. Added practices/publishing (what the public bundle may say). All verified.

## 2026-12-28
- **Redaction**: Removed environment-specific references (platforms are now "macOS and popular Linux distributions"; quotes marked […]). localscene, a private case-study project, is cited as one source at its commit with no file paths, and its domain examples are replaced by neutral ones. No preference changed, so verification stands.
- **Review**: Final review done. Open items resolved (uv tool install, ruff replaces isort and black, project dependencies need no permission but are reported, CQRS principle always and pattern selectively with read models in the write store, Kafka default and Pub/Sub on my GCP projects, camelCase for non-Python APIs with `field[gte]` comparisons, batch shapes, exact talk links, renamed repo URLs). All 68 concepts verified by human:johnandrews and marked stable.
- **Interview**: Questions 1–64 answered (confirm / change / n/a) in a pi session with claude-opus-5-5; each concept quotes its answer. Question 16 confirmed: bundles combine by layering, topic by topic via `x-pref-topic`; infra applies only to my projects or when named.
- **Evidence**: tui-builder @ 4a8790d, tuilib @ 1d8a223, localscene @ cacb65e, http-api-template (github.com/jsdrews/http-api-template) @ a8c06a6, dotfiles (github.com/jsdrews/.dotfiles) @ 58f7d16, test-graph-dbs @ 2647017, personal notes (Thoughts/Software), committed files only.
- **Creation**: Bundle created with practices/, stack/ and infra/.
