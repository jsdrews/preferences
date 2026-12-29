---
type: Practice
title: API resources and URLs
description: Plural nouns for collections with IDs for items, nested one level; non-CRUD actions are POST verb sub-resources; one path prefix; operationIds are verbNoun; a semver spec version with no URL version until a breaking change.
tags:
- api
- http
- rest
- openapi
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T22:48:23Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:53Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: api-resources
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 53
---

# API resources and URLs

- **Collections are plural nouns; items take an ID:** `/orders`,
  `/orders/{orderId}`. Nest one level at most (`/orders/counts`).[^localscene]
- **Non-CRUD actions are verb sub-resources, invoked with POST:**
  `/orders/{orderId}/cancel`, `/imports/{importId}/retry`.
- **One path prefix** (`/api`) for every route.
- **`operationId` is `verbNoun`:** `listOrders`, `getOrder`, `createOrder`,
  `countOrdersByDay`.
- **Versioning:** semver in the spec's `info.version`; no version in the URL
  until a breaking change forces `/v2` ([schema evolution](../architecture/schema-evolution.md)).
- Casing: [API casing](./casing.md).

The API is written spec-first ([spec-first APIs](../spec-first-apis.md)).

## Recorded answer

Question 53 of the preference interview:[^interview]

> confirm.

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
