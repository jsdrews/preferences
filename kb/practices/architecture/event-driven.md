---
type: Practice
title: Services communicate through events
description: Between services, share data through events rather than synchronous calls; the log is the source of truth and databases are views; events have spec-first, evolving schemas; publish with a transactional outbox to idempotent consumers; no two-phase commit.
tags:
- architecture
- event-driven
- messaging
- data-intensive
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T22:27:00Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: notes-eda
  resource: personal-notes:Software/Event Driven Architecture
  title: Personal notes, Event Driven Architecture (Kafka talk, outbox, idempotent processing, 2PC)
- id: berglund
  resource: https://www.youtube.com/watch?v=A_mstzRGfIE
  title: Tim Berglund, Event-Driven Architectures Done Right (Devoxx Poland 2021)
- id: log
  resource: https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying
  title: Jay Kreps, The Log
- id: outbox
  resource: https://learn.microsoft.com/en-us/azure/architecture/best-practices/transactional-outbox-cosmos
  title: Transactional Outbox pattern (Microsoft)
- id: asyncapi
  resource: https://www.asyncapi.com/
  title: AsyncAPI
x-pref-topic: service-communication
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 49
---

# Services communicate through events

- **Between services, events, not synchronous calls.** "Never do synchronous
  messaging" applies across services, not inside one.[^berglund]
- **The log is the source of truth; databases and apps are views of it.**[^log]
  This is [CQRS](./cqrs.md) and [derived data](./derived-data.md) across services.
- **Events have schemas that evolve compatibly**
  ([schema evolution](./schema-evolution.md)). Event APIs are spec-first with
  AsyncAPI,[^asyncapi] the event-side counterpart of
  [spec-first HTTP APIs](../spec-first-apis.md).
- **Publish reliably with a transactional outbox:** the outgoing message is
  written in the same transaction as the data.[^outbox]
- **Consumers are idempotent,** because delivery is at least once
  ([idempotency](./idempotency.md)).
- **No two-phase commit across services.**[^notes-eda]

Brokers are in [messaging](../../stack/messaging.md).

## Recorded answer

Question 49 of the preference interview:[^interview]

> confirm. I do like Kafka. Havent really used NATS. Used primarily google pubsub

[^interview]: Preference interview, 2026-12-28
[^notes-eda]: Personal notes, Event Driven Architecture (Kafka talk, outbox, idempotent processing, 2PC)
[^berglund]: Tim Berglund, Event-Driven Architectures Done Right (Devoxx Poland 2021)
[^log]: Jay Kreps, The Log
[^outbox]: Transactional Outbox pattern (Microsoft)
[^asyncapi]: AsyncAPI
