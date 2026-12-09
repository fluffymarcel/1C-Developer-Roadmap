---
title: Metadata object model
description: Choose metadata objects and connect catalogs, documents, registers, forms, and subsystems.
level: beginner
track: beginner
requires:
  - 01-platform-vs-configuration
platform_scope: 1C:Enterprise 8.x
last_verified: 2026-12-09
status: draft
---

# Metadata object model

[🇷🇺 Russian](../../ru/lessons/02-metadata-object-model.md) · [🇺🇦 Ukrainian](../../uk/lessons/02-metadata-object-model.md) · [🇬🇧 English](02-metadata-object-model.md)

## 1. Why this matters

A user asks to add a "Warehouse" to an order. A beginner immediately adds a field to the form. But a warehouse might be a document attribute, a register dimension, a default setting, a filter condition, or part of a separate reservation model. The choice affects accounting, queries, permissions, and maintenance.

## 2. What happens

Metadata describes the structure and behavior of an application solution. The main groups are:

- catalogs - domain entities that users manage and reference;
- documents - facts or events in an application process;
- registers - structures for storing information, movements, balances, or calculated data;
- enumerations - a fixed set of values when the domain is genuinely closed;
- subsystems - organization of functionality and the command interface;
- forms - presentation and user interaction;
- common modules - reusable procedures and functions with defined execution properties.

Check the exact composition and properties in the documentation for the target release.

## 3. Why it is designed this way

Objects have different lifecycles and integrity rules. A catalog answers "what entity exists", a document answers "what event occurred", and a register answers "which data or movements are being accounted for". Mixing these responsibilities creates duplication and ambiguity.

## 4. Example: an order and its warehouse

Training assumptions:

- a Warehouses catalog exists;
- a SalesOrder document references a warehouse;
- its item table contains products and quantities;
- inventory balances are stored separately in an accumulation register, not in an order attribute.

Before creating metadata, answer these questions:

1. Can one order contain items from multiple warehouses?
2. At what point is quantity reserved?
3. How does order cancellation release the reservation?
4. Are separate warehouse values needed for individual lines?
5. What happens when the document is reposted?

If the answer to the first question is yes, a warehouse attribute in the document header may not match the domain model. Do not create metadata until the business rule is clear.

## 5. Practice

1. Draw the model: Order → Items, Warehouse, Counterparty.
2. Separate reference entities from events.
3. Specify the type and required state of every attribute.
4. Decide where the movement fact is stored and how it is reversed.
5. Find a similar object in the training configuration and inspect its XML/properties.
6. Create a small object only in a test copy.

## 6. Try it yourself

Model an order where every line can refer to a different warehouse.

**Expected artifact:** an entity diagram and a table with object, purpose, key attributes, and lifecycle rules.

## 7. Check your understanding

1. Why should an item balance usually not be stored only as a catalog attribute?
2. How do you decide whether a warehouse belongs in the document header or the item table?
3. What can break if a metadata object is deleted without finding all of its references?

<details><summary>Self-check answers</summary>

1. A balance depends on movements, periods, dimensions, and accounting rules. One field often loses history and analytical detail.
2. Use the business rule and transaction grain: one warehouse per document or a warehouse per line.
3. Forms, modules, queries, roles, reports, data exchanges, extensions, and dynamic references can break.

</details>

## 8. Common failure mode

Do not conclude that an object is unused based only on text search. Dynamic references, query strings, serialized references, and external integrations may not appear in a simple grep.

## 9. Next step

Next, study BSL and execution contexts. Once the data model is chosen, implement operations against it correctly.

## 10. Sources

- [1C:Enterprise Developer Guide](https://its.1c.ru/). Open the section for the required metadata type and target release.
- [Official platform portal](https://v8.1c.ru/).

Status draft: this is a training example, not a replacement for designing the accounting model of a real organization.
