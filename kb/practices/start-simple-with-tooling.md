---
type: Practice
title: A project's tooling starts simple
description: New projects call host-installed tools from Task; containerising tools is an option to move to when portability is needed.
tags:
- tooling
- docker
- taskfile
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
- id: ht-subtasks
  resource: https://github.com/jsdrews/http-api-template/blob/a8c06a640266b5dc099366fdbee3e4911525ac3f/%7B%7Bcookiecutter.project_name%7D%7D/sub-tasks/Taskfile.yaml
  title: http-api-template sub-tasks
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: dev-tool-installation
x-pref-axis: practices
x-pref-strength: default
x-pref-interview-question: 14
---

# A project's tooling starts simple

- Start simple: tools such as `oapi-codegen` installed on the host and called from tasks.
- Move to containerised tools (one Dockerfile per tool, wired through Task subtasks, as in http-api-template) when a project needs to run anywhere with only a Docker runtime.
- Either is acceptable.

This is about the tools a **project** calls. How tools get onto a **machine**
is [installing developer tools](./installing-tools.md).

**Evidence:** localscene's `task generate` needs `oapi-codegen` on the host.[^localscene] http-api-template has `sub-tasks/*/Dockerfile` per tool.[^ht-subtasks]

## Recorded answer

Question 14 of the preference interview:[^interview]

> localscene is keeping it simple. http-api-template is doing a workflow that is likely more adaptable as all you need is the docker runtime. I'm fine using either. Projects should probably start like localscene for simplicity

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
[^ht-subtasks]: http-api-template sub-tasks
