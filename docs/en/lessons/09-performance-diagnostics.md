---
title: 1C performance and diagnostics
description: Move from "it is slow" to measurements, hypotheses, logs, and a verifiable fix.
level: pro
track: pro
requires:
  - 03-query-grain-and-joins
  - 05-transactions-locks
platform_scope: Client/server and file-based deployments; record the actual environment
last_verified: 2026-12-09
status: draft
---

# 1C performance and diagnostics

[🇷🇺 Russian](../../ru/lessons/09-performance-diagnostics.md) · [🇺🇦 Ukrainian](../../uk/lessons/09-performance-diagnostics.md) · [🇬🇧 English](09-performance-diagnostics.md)

## 1. Why this matters

A user says: "The document now takes 20 seconds to open." This is a symptom, not a diagnosis. The cause may be a query, lock, slow external service, network, DBMS load, excess server calls, or a large form dataset.

## 2. What happens

Start diagnostics by defining the scope:

- one user or everyone;
- one document or the whole configuration;
- one infobase or the entire cluster;
- continuously or after a specific release/job;
- client-side delay or server operation.

## 3. Why it works this way

The same symptom can have different causes. Optimizing without measurement may complicate code without fixing the actual problem. Capture a baseline and timeline first, test a hypothesis next, and change only one factor at a time.

## 4. Case study: a form opens slowly from time to time

Plan:

1. Compare opening time for different users and objects.
2. Check correlation with peak hours or scheduled jobs.
3. Inspect the technology log and application logs under the approved procedure for the test or production environment.
4. Check locks and long-running transactions.
5. Isolate a specific query, external call, or form event.
6. Capture measurements before the change.
7. Apply a fix and repeat the measurement under comparable conditions.

## 5. Practice

Create an incident record:

- time and time zone;
- platform and configuration versions;
- scope;
- reproduction steps;
- frequency and duration;
- recent changes;
- collected logs and metrics;
- hypothesis;
- criterion that would confirm or reject it.

Do not clear logs or restart services as the first diagnostic step.

## 6. Try it yourself

For the training scenario "the form opens slowly", create three competing hypotheses. For each, identify the data source that could test it.

**Artifact:** an incident report with baseline, hypotheses, observations, and result.

## 7. Check your understanding

1. Why is "add an index" not a universal first response?
2. What does it mean to measure before and after under comparable conditions?
3. Why must the time zone and timeline be recorded?

<details><summary>Self-check</summary>

An index can make writes slower or miss the bottleneck. A comparison must account for data volume, parameters, and environment. A reliable timeline helps correlate the incident with a release, job, or load pattern.

</details>

## 8. Common failure modes

- **Collecting excessive logs:** increases sensitive-data exposure. Collect the minimum and redact personal data.
- **Changing multiple factors at once:** destroys causal evidence.
- **Claiming a speedup without measuring again:** that is a hypothesis, not a result.
- **Restarting production at random:** may worsen the incident and destroy diagnostic evidence.

## 9. Next step

Use the [platform diagnostics skill](../../../skills/1c-platform-diagnostics/SKILL.md) and the [query performance skill](../../../skills/1c-query-performance/SKILL.md).

## 10. Sources

- [1C:Enterprise Developer Guide](https://its.1c.ru/).
- [BSL Language Server documentation](https://1c-syntax.github.io/bsl-language-server/).

Status `draft`: this is a general diagnostic plan. Logs and measurement methods must match the actual infrastructure.
