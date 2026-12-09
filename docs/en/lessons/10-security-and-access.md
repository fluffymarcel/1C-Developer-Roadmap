---
title: 1C security and access rights
description: Review roles, data access restrictions, and all read/write paths without assuming that hidden UI controls provide security.
level: pro
track: pro
requires:
  - 02-metadata-object-model
  - 04-bsl-module-context
platform_scope: 1C:Enterprise 8.x; the exact access-control approach depends on configuration and release
last_verified: 2026-12-09
status: draft
---

# 1C security and access rights

[🇷🇺 Russian](../../ru/lessons/10-security-and-access.md) · [🇺🇦 Ukrainian](../../uk/lessons/10-security-and-access.md) · [🇬🇧 English](10-security-and-access.md)

## 1. Why this matters

A form for a manager hides the "Delete" button. But the user may still delete the object through another mechanism or call a server procedure. A hidden button is not a security boundary.

## 2. What happens

The access model includes roles, access-group profiles, data access restrictions, programmatic permission checks, and privileged sections. For every operation, identify who performs the action and which path it takes to reach the data.

## 3. Why it works this way

The same data may be reachable through forms, lists, reports, background jobs, common modules, and integrations. Checking permissions only in the UI allows an alternate entry point to bypass the restriction. Security must be enforced at the layers that actually control access.

## 4. Case study: a manager can see only their warehouse

Determine:

- how the user's warehouse membership is calculated;
- where the rule is stored;
- which metadata objects and registers contain warehouse data;
- whether reports and exchanges apply the same filter;
- whether privileged modules bypass normal checks;
- what happens when no warehouse is associated with the user.

Do not assume that a "Warehouse" attribute or a hidden column automatically restricts data access.

## 5. Practice

1. List actors and operations: read, create, update, delete, post, administer.
2. Build a role × object × action matrix.
3. Find every access path to protected data.
4. Check restrictions at the query and platform-mechanism layers.
5. Find where privileged mode is enabled and review its smallest possible scope.
6. Check user input and ensure untrusted text is not dynamically executed.
7. Ensure secrets are absent from BSL, Git, CLI arguments, and logs.
8. Create positive and negative tests for different roles.

## 6. Try it yourself

Create two users for synthetic "Warehouse A" and "Warehouse B" data. One user should read only Warehouse A, the other only Warehouse B. Test access through a form, a report, and any available alternate route.

**Artifact:** an access matrix and a test report containing actual access denials.

## 7. Check your understanding

1. Why is hiding a command not a reliable access control?
2. Why is privileged mode dangerous when enabled for an entire module?
3. How do you prove that access is denied rather than merely showing that a button is hidden?

<details><summary>Self-check</summary>

Checks are required at the protected-data layer, along with negative tests through every relevant entry point. A privileged section must be minimal and justified. Access denial is demonstrated by the operation actually being rejected.

</details>

## 8. Common failure modes

- **The role is checked only on a form:** also inspect queries, common modules, reports, and APIs.
- **Privileged mode is too broad:** narrow the section, record the reason, and add review.
- **A secret appears in code:** revoke or rotate it, stop using it, and inspect Git history and logs.
- **No negative test exists:** access control cannot be reported as verified.

## 9. Next step

Use the [security and access skill](../../../skills/1c-security-access/SKILL.md) and the [quality principles](../../ru/METHOD.md). A specific legal assessment needs the applicable legal source and jurisdiction.

## 10. Sources

- [1C:Enterprise Developer Guide](https://its.1c.ru/).
- [Official platform portal](https://v8.1c.ru/).

Status `draft`: this training example does not certify compliance with a particular law or security standard.
