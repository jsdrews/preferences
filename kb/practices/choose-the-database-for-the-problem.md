---
type: Practice
title: Choose the database for the problem
description: 'There is no default database: pick the one that fits the data and access patterns, weighing that SQL is the most familiar to other people.'
tags:
- database
- design
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:53:34Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:53:34Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: database-choice
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 11
---

# Choose the database for the problem

- Decide per problem: document (MongoDB), graph (Neo4j) or relational (Postgres).
- Your experience, most to least: MongoDB, Neo4j, SQL. SQL counts in its favour because it is the most familiar to other people.
- Use a database feature only when it earns its place; drop extensions that don't.
- Conventions for each choice are in [databases](../stack/databases.md).

**Applies when:** choosing storage for a new service or a major change.

**Evidence:** localscene's database decision.[^localscene]

## Recorded answer

Question 11 of the preference interview:[^interview]

> confirm. Database however depends on the problem being solved. I have most experience in mongo (see http-api-template -- ignore Gin being used) and graph DBs via neo4j. I am least experienced in SQL but it is the most familiar to people

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
