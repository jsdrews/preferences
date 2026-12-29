# Stack

Languages, libraries and tools. Defaults wherever I choose the tools.

<!-- kb:index -->
- [API code generation tools](./api-codegen.md) - Go servers are generated with oapi-codegen (chi server, models, embedded spec); TypeScript clients with openapi-typescript and openapi-fetch.
- [bash is the shell](./shell.md) - bash is the main shell, for scripts and for commands given to me to run; fish is only my interactive shell at home.
- [CLIs use cobra](./cli-framework.md) - cobra for almost every CLI; pflag or the stdlib flag package for quick, small tools.
- [Database conventions](./databases.md) - Postgres — lib/pq, hand-written SQL, goose migrations embedded in the binary; MongoDB — the official Go driver, validation in code, migrations tool open; Neo4j — docker compose, Cypher in .cyp files run by tasks, CSV + MERGE loads, official driver.
- [direnv for local environment](./direnv.md) - Local environment variables and secrets are loaded with direnv from a gitignored .envrc, with a committed .envrc.template.
- [Formatters per language](./formatters.md) - Code is auto-formatted with gofmt + goimports (Go), ruff for imports and formatting (Python), prettier (JS/TS), stylua (Lua) and clang-format (C/C++); agents format the same way and add no other formatters without asking.
- [Go is the default language](./go.md) - Go, on the latest stable release, is the default for CLIs, TUIs, services and developer tooling.
- [Go service libraries](./go-services.md) - Go services use chi for routing, go-chi/httprate for rate limiting and log/slog for logs — no web frameworks.
- [Messaging and event tooling](./messaging.md) - Kafka is the default broker (Google Pub/Sub on my own GCP projects, per infra); NATS is untried. Event APIs are described with AsyncAPI, with asyncapi-codegen for Go.
- [Terminal UIs are built with tuilib](./terminal-uis.md) - tuilib provides components and styling for about 99% of terminal UIs, with Bubble Tea as the runtime; gaps are fixed in tuilib.
- [uv for anything Python](./python-uv.md) - All Python work goes through uv — uv run by default, uv init/add/sync for projects, uv tool for CLIs — never pip or venv directly.
- [Verification tooling](./verification-tooling.md) - Verification is built with agent skills (pstack's create- and maintain-verification skills), real-binary journeys driven in tmux, and TLA+/TLC models, each behind a task.
- [Web frontends use React with TypeScript](./frontend.md) - Default web stack: React + TypeScript + Vite, Tailwind v4 + shadcn/ui, TanStack Query, React Router, OpenAPI-generated types, Vitest; plain readable React.
- [YAML for configs people write](./config-format.md) - Configuration that people write is YAML, parsed in Go with gopkg.in/yaml.v3.
<!-- /kb:index -->
