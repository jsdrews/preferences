---
type: Practice
title: Eventual consistency by default
description: Always prefer eventual consistency — strong consistency only inside one aggregate or transaction; show staleness instead of hiding it; the server's latest observation is the truth; idempotent consumers and replayable logs make every view converge.
tags:
- architecture
- eventual-consistency
- event-driven
- data-intensive
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T22:36:10Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: tl-context
  resource: https://github.com/jsdrews/tuilib/blob/1d8a223b06e955ae7bc8f3f9693088763ccc971c/CONTEXT.md
  title: tuilib glossary (Stale, Committed/Answered query, Claim, Observation)
x-pref-topic: consistency-model
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 51
---

# Eventual consistency by default

**Why:** I would rather debug the latency of a system coming up to state than
debug synchronous calls and why they went wrong.

- **Eventual consistency between services and between write and read
  models.** Strong consistency only inside one aggregate or transaction, where
  an invariant needs it ([domain model](./domain-model.md)).
- **Show staleness, don't hide it.** Stale data stays visible, marked, until
  the new answer arrives (tuilib dims stale rows; a row spins until the server
  confirms).[^tl-context]
- **The server's latest observation is the truth.** Local guesses (tuilib's
  claims) only cover the gap and never outrank the data.[^tl-context]
- **Converge:** [idempotent](./idempotency.md) consumers and replayable logs
  ([event sourcing](./event-sourcing.md)) let every view catch up.

## Recorded answer

Question 51 of the preference interview:[^interview]

> confirm. I always prefer eventual consistency. I would rather debug the latency of the system coming up to state rather than synchronous calls and why they have gone wrong

[^interview]: Preference interview, 2026-12-28
[^tl-context]: tuilib glossary (Stale, Committed/Answered query, Claim, Observation)
