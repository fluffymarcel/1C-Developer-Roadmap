---
title: Transactions, locks, and reposting
description: Preserve business invariants during writes, cancellation, concurrent work, and retries.
level: advanced
track: advanced
requires:
  - 03-query-grain-and-joins
  - 04-bsl-module-context
platform_scope: 1C:Enterprise 8.x; verify lock mode and exact API for the target release
last_verified: 2026-12-09
status: draft
---

# Transactions, locks, and reposting

[🇷🇺 Russian](../../ru/lessons/05-transactions-locks.md) · [🇺🇦 Ukrainian](../../uk/lessons/05-transactions-locks.md) · [🇬🇧 English](05-transactions-locks.md)

## 1. Why this matters

Two users post shipment documents at the same time. Both calculations show enough stock, but together they ship more than exists. A simple "balance is positive" check does not solve concurrency.

## 2. What happens

A transaction groups operations into a consistent unit: changes are committed or rolled back according to platform mechanics and error handling. Locks coordinate competing operations. 1C provides more than one locking approach; the selected mechanism must match the mode and data model.

## 3. Why it works this way

A check and a write performed as independent actions create a race window: another process can change the data between them. The business invariant must be checked in a consistent context, and access to the shared resource must be synchronized correctly.

## 4. Case study: insufficient stock during concurrent shipments

The opening balance is 10. User A wants to ship 7, and user B wants to ship 6. If both independently read 10 before writing, both may consider their operation valid. The combined shipment would be 13.

Determine:

- where the balance is stored;
- which dimensions define the contested resource;
- when validation occurs;
- which locking and transaction strategy is used;
- what happens on a conflict or timeout.

## 5. Practice

1. State the invariant: a movement must not make the balance negative.
2. Identify the resource key, such as item + warehouse + characteristic.
3. Identify the read and write points.
4. Study the configuration's lock mode and existing patterns.
5. Design the lock acquisition order and operation sequence.
6. Test reposting and cancellation.
7. Simulate concurrent calls in a training infobase or test environment.

## 6. Try it yourself

Create a test model with an opening balance of 10 and two shipments of 7 and 6 units. Describe the acceptable result and what the second user should see.

**Artifact:** a test plan with the invariant, lock points, a two-session timeline, and negative scenarios.

## 7. Check your understanding

1. Why does a simple balance check before writing not guarantee correctness?
2. Why must the resource key and lock acquisition order be defined?
3. How is reposting the same document different from creating a new document with the same data?

<details><summary>Self-check</summary>

Examine the race between reading and writing, transaction consistency, and the rules for creating or replacing movements during reposting. Do not assume duplicates are eliminated merely because one balance check was moved to the server.

</details>

## 8. Common failure modes

- **Long transaction:** increases lock hold time.
- **Deadlock:** inspect resource access order and competing scenarios.
- **Retry after timeout:** the client may not know whether the database committed the operation. An idempotency strategy is required.
- **Cancellation does not remove the effect:** check movement registration and deletion.

## 9. Next step

Continue with [test engineering](06-test-engineering.md) and [integration idempotency](../../ru/lessons/07-integration-idempotency.md).

## 10. Sources

- [1C:Enterprise Developer Guide](https://its.1c.ru/) - transactions, locks, and registers.
- [BSL Language Server](https://1c-syntax.github.io/bsl-language-server/) - static diagnostics do not prove the absence of a concurrency defect.

Status `draft`: the example is illustrative. Actual behavior and lock APIs must be checked in the target platform mode.
