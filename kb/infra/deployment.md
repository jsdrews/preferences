---
type: Infrastructure Choice
title: Deploying to GCP with Terraform
description: Terraform in the repo with GCS state; GCP Cloud Run, Artifact Registry, Secret Manager, Scheduler and Firebase Hosting; GitHub Actions with Workload Identity Federation; deploys on release tags.
tags:
- infra
- gcp
- terraform
- ci
- deployment
status: stable
generated:
  by: pi/claude-opus-5-5
  at: '2026-12-28T23:42:26Z'
verified:
  by: human:johnandrews
  at: '2026-12-28T23:58:19Z'
sources:
- id: interview
  resource: /log.md
  title: Preference interview, 2026-12-28 (see log.md)
- id: localscene
  resource: https://github.com/jsdrews/localscene/tree/cacb65eb7bfa3147d861b5a571b1ff16f73515ef
  title: localscene (private case-study project) @ cacb65e
x-pref-topic: deployment
x-pref-axis: infra
x-pref-strength: default
x-pref-interview-question: 15
---

# Deploying to GCP with Terraform

- **Infrastructure as code:** Terraform in the repo (`infra/`), never console changes. State in a versioned, locked GCS bucket.
- **Hosting:** GCP — Cloud Run for services and jobs, Artifact Registry, Secret Manager, Cloud Scheduler; Firebase Hosting for static web apps.
- **Messaging:** Google Pub/Sub ([messaging](../stack/messaging.md) otherwise defaults to Kafka).
- **Secrets:** Terraform creates empty secrets and access; values are added out of band (`gcloud secrets versions add`).
- **CI:** GitHub Actions, authenticating with Workload Identity Federation (no stored keys). CI calls tasks ([Taskfile entrypoint](../practices/taskfile-entrypoint.md)).
- **Releases:** deploy on a release tag, with a manual deploy button for re-deploys and rollbacks; pull requests show `terraform plan`.
- **Not Kubernetes** for these projects (http-api-template's Helm/helmfile is not the direction).

**Applies when:** in my own projects, or when a prompt names this bundle for infra. Never a default elsewhere ([root index](../index.md)).

**Evidence:** localscene's deployment decisions.[^localscene]

## Recorded answer

Question 15 of the preference interview:[^interview]

> confirm with localscene. Unlikely for personal projects I will use kubernetes.

Final review, on the default broker (Pub/Sub on my GCP projects):

> 3

[^interview]: Preference interview, 2026-12-28
[^localscene]: localscene (private case-study project)
