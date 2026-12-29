---
type: Stack Choice
title: Messaging and event tooling
description: Kafka is the default broker (Google Pub/Sub on my own GCP projects, per infra); NATS is untried. Event APIs are described with AsyncAPI, with asyncapi-codegen for Go.
tags:
- messaging
- kafka
- pubsub
- asyncapi
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:42:26Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:58:00Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: asyncapi-codegen
  resource: https://github.com/lerenn/asyncapi-codegen
  title: lerenn/asyncapi-codegen
x-pref-topic: messaging
x-pref-axis: stack
x-pref-strength: default
x-pref-interview-question: 49
---

# Messaging and event tooling

- **Kafka:** the default, and preferred.
- **Google Pub/Sub:** the broker I've used most; the default on my own GCP
  projects ([infra](../infra/deployment.md)).
- **NATS:** not really used.
- **Event API specs:** AsyncAPI, with `asyncapi-codegen` for Go.[^asyncapi-codegen]

The practice is [services communicate through events](../practices/architecture/event-driven.md).


## Recorded answer

Question 49 of the preference interview:[^interview]

> I do like Kafka. Havent really used NATS. Used primarily google pubsub

Final review, on the default broker (option 3, by environment):

> 3

[^interview]: Preference interview, 2026-12-28
[^asyncapi-codegen]: lerenn/asyncapi-codegen
