---
type: Stack Choice
title: Database conventions
description: Postgres — lib/pq, hand-written SQL, goose migrations embedded in the binary; MongoDB — the official Go driver, validation in code, migrations tool open; Neo4j — docker compose, Cypher in .cyp files run by tasks, CSV + MERGE loads, official driver.
tags:
- database
- postgres
- mongodb
- neo4j
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:34:57Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:58:00Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: tg-neo4j
  resource: https://github.com/jsdrews/test-graph-dbs/tree/2647017d9f5b95da5f50da956c89b48fe3fb38f1/neo4j
  title: test-graph-dbs neo4j experiment
- id: ht-migrations
  resource: https://github.com/jsdrews/http-api-template/blob/a8c06a640266b5dc099366fdbee3e4911525ac3f/%7B%7Bcookiecutter.project_name%7D%7D/db/mongo/migrations/Dockerfile
  title: http-api-template Mongo migrations image
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: database-conventions
x-pref-axis: stack
x-pref-strength: default
x-pref-interview-question:
- 11
- 29
- 30
---

# Database conventions

**Postgres** (as in localscene[^localscene]):
- `lib/pq`, SQL written by hand in a store package, no ORM.
- goose migrations embedded in the server binary, run by a command and a task. Rules in [migrations fix forward](../practices/fix-forward-migrations.md).
- Local database via docker compose.

**MongoDB** (*to revisit next time I use it*):
- Driver: `go.mongodb.org/mongo-driver`.
- Migrations: previously migrate-mongo (a Node tool, run from a Docker image in
  http-api-template).[^ht-migrations] Open to another migration tool (e.g.
  golang-migrate's MongoDB driver). Not mongoose, which is an ODM.
- Validation: in application code, not `$jsonSchema` on collections (that would be nice-to-have).
- `schemas/` in http-api-template holds **API** schemas, not database schemas.
  No workflow yet for defining the database schema.

**Neo4j** (*to revisit next time I use it*):
- Local: docker compose, with the APOC and n10s plugins when needed.[^tg-neo4j]
- Cypher lives in versioned `.cyp` files, run through tasks with `cypher-shell`.
- Bulk loads: CSV plus `MERGE`, batched with `CALL { … } IN TRANSACTIONS`, so a reload is safe.
- Driver: the official one for the language (`neo4j-go-driver` in Go).

Which one to choose is a [practice](../practices/choose-the-database-for-the-problem.md).

## Recorded answer

Questions 11, 29 and 30 of the preference interview:[^interview]

> (Q11) confirm (see the database answer)

> (Q29) it's been a while so next time i work with mongo i will likely update these: go.mongodb.org/mongo-driver for driver, migrations i think there is a node tool in the http-api-template repo i was using but, i would be happy to use another tool like mongoose. Schema validation would be nice but usually i do that in the code itself. The schemas/ folder is not DB schema from API schema. The db schema would be defined somewhere else (no workflow for that yet)

> (Final review, on mongoose) 1 -- ignore mongoose

> (Q30, on the Neo4j conventions drawn from test-graph-dbs) confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
[^ht-migrations]: http-api-template Mongo migrations image
[^tg-neo4j]: test-graph-dbs neo4j experiment
