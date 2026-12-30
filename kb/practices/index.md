# Practices

How work is done. Independent of environment.

<!-- kb:index -->
- [API design](./api/index.md) - A standard for HTTP APIs, written spec-first.
- [Architecture practices](./architecture/index.md) - How systems are structured: Clean Architecture, Domain-Driven Design and data-intensive design.
- [Go practices](./go/index.md) - How Go code is written and structured. Go is the default language.
- [Knowledge bundles](./knowledge-bundles/index.md) - How code repos build, check, version and ship their knowledge bundles.
- [A project's tooling starts simple](./start-simple-with-tooling.md) - New projects call host-installed tools from Task; containerising tools is an option to move to when portability is needed.
- [A shared domain vocabulary defines the codebase](./domain-vocabulary.md) - Each codebase is defined by a well-designed domain vocabulary (a glossary with terms to avoid) built with domain-modelling principles, and code, docs, plans and agents use it consistently.
- [Agents work in clear, structured steps](./agent-workflow.md) - I drive and agents assist — dry, unopinionated, doing tasks; workflows stand on their own without agents; repeatable work becomes deterministic scripts; correctness is proven; agents state goals before acting, don't assume and don't loop.
- [Choose the database for the problem](./choose-the-database-for-the-problem.md) - There is no default database: pick the one that fits the data and access patterns, weighing that SQL is the most familiar to other people.
- [Comments are few, short, and say why](./comments.md) - Keep comments to a minimum; when one is needed it is concise and explains why (a constraint, a rejected alternative), never what the code already says.
- [Commit messages use Conventional Commits](./commit-messages.md) - Agents rarely write commit messages; when asked, they use Conventional Commits — type(scope) summary, lower-case, imperative, no trailing period.
- [Docs follow the code](./docs-follow-code.md) - Code is the source of truth and docs reflect it, for people and agents; update docs in the same change as the behaviour, and don't create new doc files unless asked.
- [Every consumer-visible change goes in the changelog](./changelog.md) - Record consumer-visible changes in CHANGELOG.md under Unreleased in the same change; breaking entries carry a before/after migration; Go renames use //go:fix inline; release tooling picks the version.
- [HTTP APIs are spec-first](./spec-first-apis.md) - An HTTP API starts as a hand-written OpenAPI spec, which is the source of truth; server and client code is generated from it.
- [I own git](./git-is-mine.md) - Agents never stage, commit or push unless I ask, and never run destructive or shared-state git operations without asking; read-only git is always fine.
- [Installing developer tools](./installing-tools.md) - Agents never install anything without my explicit permission. Tools come from my dotfiles (pinned versions into ~/.local/bin), from whatever a shared or managed machine provides, from Nix, or from Docker images — never brew or sudo installs by an agent. I develop on macOS and on Linux (CentOS 7, Rocky 9 and other popular distributions).
- [Knowledge bundle conventions](./knowledge-bundles.md) - Knowledge lives in OKF bundles under kb/, preferences use the practices/stack/infra axes, and published bundles link to GitHub, never local paths.
- [Migrations fix forward](./fix-forward-migrations.md) - Never edit an applied migration; fix forward with a new one, and don't write down migrations.
- [Plan non-trivial changes in a spec first](./spec-before-code.md) - Non-trivial changes get a spec before code; the tool is undecided between OpenSpec, GitHub spec-kit, Matt Pocock's to-spec/to-tickets and pstack's architect.
- [Prove tests and checks can fail](./prove-checks-can-fail.md) - A test or check is only trusted once it's been shown to pass on correct code and fail on broken code — mutants break one thing in a temporary copy and each must be caught, against a passing baseline, through a task.
- [Scaffold new projects with agent skills](./scaffold-with-skills.md) - Project scaffolding is shifting from cookiecutter/cruft templates to agent skills; don't reach for cruft by default.
- [Secrets stay out of the repo and out of output](./secrets-stay-out-of-the-repo.md) - Real secret values live only in a gitignored local env file; agents never commit it, print it, or put secrets in code or config.
- [Small, focused libraries over frameworks](./small-libraries-over-frameworks.md) - Prefer small libraries that each do one thing over large frameworks that own the program's structure.
- [Stick to the stack](./stick-to-the-stack.md) - Agents use only what the selected stack preferences name; anything outside them needs me to say so, by naming other stack preferences or asking for it.
- [Structured logs with fields](./structured-logging.md) - Log structured records with fields, never formatted strings; JSON in production, text locally.
- [Taskfile is every repo's entrypoint](./taskfile-entrypoint.md) - Every repo exposes its workflows as Taskfile tasks, and CI calls tasks instead of writing its own commands.
- [Testing strategy](./testing-strategy.md) - Use the cheapest test that catches the regression, run every test through Task so humans and CI run the same thing, gate tests that need outside resources, and cross-check rules written more than once; formal and user-level verification are being built out.
- [Validate at the boundaries, trust the inside](./error-handling.md) - Validate input at system boundaries, trust internal calls, fix root causes rather than guarding symptoms, and never fail silently — return partial data and the error together.
- [What the published bundle may say](./publishing.md) - This bundle is public — no references to work or work environments, and private repos are case studies cited without file paths or details of how they're built.
- [Writing is concise](./concise-writing.md) - Comments and documents are as concise as possible, with no slop.
<!-- /kb:index -->
