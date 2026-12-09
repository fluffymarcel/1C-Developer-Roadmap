---
title: Integrations: redelivery, timeouts, and idempotency
description: Design 1C integrations with external APIs for uncertain outcomes, retries, and duplicate prevention.
level: advanced
track: advanced
requires:
  - 03-query-grain-and-joins
  - 05-transactions-locks
platform_scope: HTTP/JSON API in 1C:Enterprise 8.x; verify the specific client/server API
last_verified: 2026-12-09
status: draft
---

# Integrations: redelivery, timeouts, and idempotency

[🇷🇺 Russian](../../ru/lessons/07-integration-idempotency.md) · [🇺🇦 Ukrainian](../../uk/lessons/07-integration-idempotency.md) · [🇬🇧 English](07-integration-idempotency.md)

## 1. Why this matters

An external system sends an order. 1C saves it, but the HTTP response is lost due to a network failure. The external system sees a timeout and retries the request. Without protection, a second order is created.

## 2. What happens

A timeout means the caller did not receive a response in time. It does not prove that the server failed to perform the operation. The integration must distinguish a transport response from the actual business effect.

Idempotency means that retrying a request with the same logical key does not create a second business effect.

## 3. Why it works this way

A plain HTTP call does not guarantee exactly-once delivery. A message may be delivered again, a response may be lost, or a process may stop between writing data and sending an acknowledgment. Reliability depends on a durable key, an intake ledger, and a consistent write.

## 4. Case study: retrying an order POST

Proposed contract:

- the external source sends an `idempotency_key`;
- 1C stores the key and processing result;
- the same key with the same payload returns the previous result;
- the same key with a different payload returns a conflict;
- key validation and the business write are performed consistently.

This is an architectural pattern. The implementation must be checked against the transaction mechanisms and API of the actual configuration.

## 5. Practice

1. Define the JSON contract, required fields, and schema versions.
2. Identify the key issuer and uniqueness scope for the idempotency key.
3. Decide where the key and result are stored.
4. Define transaction boundaries.
5. Specify timeout, retry policy, backoff, and errors that must not be retried.
6. Add a correlation ID for tracing.
7. Keep tokens and personal data out of logs.
8. Write tests for "response lost after write", "same key", and "same key with a different body".

## 6. Try it yourself

Create a sequence diagram for the external system and 1C. Show what happens when a timeout occurs after the document is committed and the request is delivered again.

**Artifact:** API contract, key-storage design, interaction diagram, and test set.

## 7. Check your understanding

1. Why does a timeout not prove that an operation failed?
2. What should happen when the key is the same but the payload differs?
3. Why does storing the key only in process memory fail after a restart?

<details><summary>Self-check</summary>

Use durable storage, validate the key before applying the business effect, and write the result consistently. A retry with different content must be detected as a conflict, not silently return the previous result.

</details>

## 8. Common failure modes

- **A new key is generated for every retry:** the system cannot recognize a duplicate.
- **The key is stored separately from the document:** a crash between writes creates inconsistent state.
- **Retrying a business error:** repeats a request that is known to be invalid.
- **A token appears in logs:** a secret can leak into monitoring systems.

## 9. Next step

Related topics: [transactions and locks](05-transactions-locks.md), [testing](06-test-engineering.md), and the [integration engineering skill](../../../skills/1c-integration-engineering/SKILL.md).

## 10. Sources

- [1C:Enterprise Developer Guide](https://its.1c.ru/).
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) for formalizing API contracts.
- [BSL Language Server](https://1c-syntax.github.io/bsl-language-server/). Tooling does not replace a business-effect test.

Status `draft`: the design is architectural; the actual behavior of a specific HTTP integration still requires testing.
