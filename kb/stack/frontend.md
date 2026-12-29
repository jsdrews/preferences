---
type: Stack Choice
title: Web frontends use React with TypeScript
description: 'Default web stack: React + TypeScript + Vite, Tailwind v4 + shadcn/ui, TanStack Query, React Router, OpenAPI-generated types, Vitest; plain readable React.'
tags:
- frontend
- react
- typescript
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T20:39:30Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:58:00Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: web-frontend
x-pref-axis: stack
x-pref-strength: default
x-pref-interview-question: 8
---

# Web frontends use React with TypeScript

- React with TypeScript, built with Vite, as a static app that gets all data from the API.
- Tailwind CSS v4 and shadcn/ui (Radix), styled with theme tokens, never raw colour values.
- TanStack Query for API data; React Router for addresses, and the address is the source of truth.
- API types generated from the OpenAPI spec (`openapi-typescript`, `openapi-fetch`); no hand-written URLs.
- Vitest and Testing Library; ESLint.
- Plain, readable React: function components and hooks, no clever abstractions. You direct UI code more than you write it, and are learning React.
- Background: limited frontend experience; you liked Vue.js, and accept React for its breadth.

**Evidence:** localscene's web app.[^localscene]

## Recorded answer

Question 8 of the preference interview:[^interview]

> (Q7) I dont have alot of frontend experience/preference but, when i coded I liked vue.js but, I am willing to use react for it's breadth of support, features and familiarity. (Q8) confirm

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
