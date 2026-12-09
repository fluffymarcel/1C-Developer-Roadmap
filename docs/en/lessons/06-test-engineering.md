---
title: 1C testing: from acceptance criteria to reproducible results
description: Build a test pyramid and verify functionality without presenting a test plan as an executed test.
level: advanced
track: advanced
requires:
  - 05-transactions-locks
platform_scope: 1C:Enterprise 8.x; tools and availability depend on the environment
last_verified: 2026-12-09
status: draft
---

# 1C testing: from acceptance criteria to reproducible results

[🇷🇺 Russian](../../ru/lessons/06-test-engineering.md) · [🇺🇦 Ukrainian](../../uk/lessons/06-test-engineering.md) · [🇬🇧 English](06-test-engineering.md)

## 1. Why this matters

"The document posted" does not mean "the accounting logic is correct." It may have created incorrect movements, skipped an access check, failed on reposting, or broken under concurrent work.

## 2. What happens

Different testing levels answer different questions:

- unit testing checks isolated logic;
- component testing checks a module or object in a limited environment;
- integration testing checks interaction with an infobase and external systems;
- acceptance testing confirms a business outcome;
- UI/E2E testing checks a user journey in a specific client mode.

## 3. Why it is designed this way

Test cost and coverage differ. A UI test is slower and more fragile than a unit check, but it may find interaction defects. Critical invariants therefore need to be tested at the level capable of reproducing the relevant risk, rather than trying to cover everything with one tool.

## 4. Case study: a shipment document

Criterion: reposting the same document must not duplicate movements.

Minimum scenarios:

1. Post the document.
2. Repost it without changing data.
3. Change the quantity and repost.
4. Cancel posting.
5. Attempt to post with insufficient stock.
6. Run concurrent posting in two sessions if concurrency is part of the risk.

For every scenario, record initial data, steps, and expected and actual movements.

## 5. Practice

1. Rewrite requirements as testable criteria.
2. Build a matrix of positive, negative, and boundary cases.
3. Prepare synthetic fixtures with fixed dates and settings.
4. Choose the test level.
5. Record the tool and its version.
6. Run the test against an isolated infobase.
7. Save the log, status, version, and actual result.
8. For each defect, add a test that reproduces it before the fix and passes afterward.

## 6. Try it yourself

Create eight tests for an "Order" document, including retries, cancellation, permissions, empty data, and concurrent changes.

**Artifact:** `test-plan.md` with prerequisites, data, steps, expected result, and actual execution status.

## 7. Check your understanding

1. What does a successful static analysis run prove?
2. Why does a UI test not replace a transaction-logic test?
3. When should the status be `NOT_RUN` rather than `PASS`?

<details><summary>Self-check</summary>

Static analysis checks only the classes of rules implemented in that analyzer. A UI test covers a user-interface path, not every data combination. Use `NOT_RUN` when the scenario was not executed and no actual result exists.

</details>

## 8. Common failure modes

- **A test passes only with local data:** check hidden dependencies and fixtures.
- **The scenario is unstable:** record time, environment, and infobase state.
- **The report contains only a green status:** include actual logs and expected/actual results.
- **The analyzer could not parse a file:** do not count that file as checked.

## 9. Next step

For UI automation, study [Vanessa Automation](https://github.com/vanessa-opensource/vanessa-automation). For BSL diagnostics, use [BSL Language Server](https://github.com/1c-syntax/bsl-language-server).

## 10. Sources

- [Vanessa Automation](https://github.com/vanessa-opensource/vanessa-automation).
- [BSL Language Server](https://1c-syntax.github.io/bsl-language-server/).

Status `draft`: test scenarios have been defined; actual 1C platform tests have not been executed in this package.
