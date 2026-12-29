---
type: Practice
title: Message-based concurrency over locks
description: Share state by passing messages to a single owner rather than sharing memory under locks — easier to extend, update, mock, debug and order; locks are a last resort for small private leaf state.
tags:
- architecture
- concurrency
- messaging
- go
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:52:29Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:02Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: hettinger
  resource: https://www.youtube.com/watch?v=9zinZmE3Ogk
  title: Raymond Hettinger, Keynote on Concurrency (PyBay 2017)
- id: armstrong
  resource: https://www.guug.de/veranstaltungen/ffg2003/papers/ffg2003-armstrong.pdf
  title: Joe Armstrong, Concurrency Oriented Programming in Erlang (SICS, 2003)
- id: go-proverbs
  resource: https://go-proverbs.github.io/
  title: Go Proverbs
- id: tl-arch
  resource: https://github.com/jsdrews/tuilib/blob/1d8a223b06e955ae7bc8f3f9693088763ccc971c/docs/architecture.md
  title: tuilib architecture (async work)
x-pref-topic: concurrency-model
x-pref-axis: practices
x-pref-strength: strong
x-pref-interview-question: 52
---

# Message-based concurrency over locks

**Why:** message-based systems are easier to extend, update, mock and debug,
and easier to reason about. Order is easier to guarantee when one owner
processes messages in sequence.

- **Share memory by communicating**, not the reverse.[^go-proverbs] Go leans
  into this.
- **Every piece of mutable state has one owner** (a goroutine, a loop, an
  actor); others send it messages. Bubble Tea's update loop is this model, and
  in tuilib nothing outside the loop touches a model.[^tl-arch]
- **Remove sharing before serialising it.** Locks are a last resort, for small
  private leaf state, never held across I/O.
- **The same idea at system scale:** [events between services](./event-driven.md).
- Go specifics: [context and concurrency](../go/context-and-concurrency.md).

**References:** Raymond Hettinger, *Keynote on Concurrency* (PyBay 2017);[^hettinger]
Joe Armstrong, *Concurrency Oriented Programming in Erlang* (2003), and his
many talks on message-passing concurrency.[^armstrong]

## Recorded answer

Question 52 of the preference interview:[^interview]

> confirm. Also a reference is raymond hettinger's Keynote on Concurrency (PyBay 2017) and joe armstrong's many talks on message based concurrency. I think message based concurrency makes for systems that are more easily extended, updated, mocked, debug, etc and easy to work with. Message based concurrency it's easier to guarantee order. Golang leans into this philosophy too.

[^interview]: Preference interview, 2026-12-28
[^hettinger]: Raymond Hettinger, Keynote on Concurrency (PyBay 2017)
[^armstrong]: Joe Armstrong, Concurrency Oriented Programming in Erlang (SICS, 2003)
[^go-proverbs]: Go Proverbs
[^tl-arch]: tuilib architecture (async work)
