---
type: Practice
title: API authentication
description: APIs take OAuth 2 access tokens as Bearer (never ID tokens); browser apps keep no tokens in JavaScript (a backend-for-frontend with an HttpOnly session cookie); services use client credentials or workload identity; authorise by scope at the boundary; only rate-limited public reads are anonymous.
tags:
- api
- security
- oauth2
- auth
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:08:10Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:56:53Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: notes-security
  resource: personal-notes:Software/Security
  title: Personal notes, Security (OAuth 2, tokens, browser secrets)
- id: id-vs-access
  resource: https://oauth.net/id-tokens-vs-access-tokens/
  title: ID tokens vs access tokens (oauth.net)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: api-auth
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 61
---

# API authentication

- **APIs take OAuth 2 access tokens**, `Authorization: Bearer`. ID tokens tell
  the client who logged in; they are never sent to APIs.[^id-vs-access]
- **Browser apps keep no tokens in JavaScript.** A backend-for-frontend holds
  them and gives the browser an `HttpOnly`, `Secure`, `SameSite` session cookie.[^notes-security]
- **Services authenticate with client credentials or workload identity,**
  never shared user tokens or long-lived static keys (e.g. CI using
  Workload Identity Federation).
- **Authorise by scopes or claims at the boundary** (middleware), then pass an
  identity inward, not the raw token ([error handling](../error-handling.md)).
- **Only public reads may be anonymous,** and they are rate-limited
  (as localscene's public routes are).[^localscene]
- Secrets never live in the repo ([secrets](../secrets-stay-out-of-the-repo.md)).

## Recorded answer

Question 61 of the preference interview:[^interview]

> confirm

[^interview]: Preference interview, 2026-12-28
[^notes-security]: Personal notes, Security (OAuth 2, tokens, browser secrets)
[^id-vs-access]: ID tokens vs access tokens (oauth.net)
[^localscene]: localscene (private case-study project)
