---
title: Platform, configuration, and infobase
description: Distinguish the runtime platform, the application definition, and the stored data.
level: beginner
track: beginner
requires: []
platform_scope: 1C:Enterprise 8.x; verify details against the installed release
last_verified: 2026-12-09
status: draft
---

# Platform, configuration, and infobase

[🇷🇺 Russian](../../ru/lessons/01-platform-vs-configuration.md) · [🇺🇦 Ukrainian](../../uk/lessons/01-platform-vs-configuration.md) · [🇬🇧 English](01-platform-vs-configuration.md)

## 1. Why this matters

A developer hears: "Update 1C; the configuration has an error." But updating the platform, updating the configuration, and changing data are three different operations with different risks. Confusing the layers makes it easy to change the wrong component.

## 2. What is happening

- **Platform** provides the runtime environment, built-in language, metadata objects, client modes, and storage mechanisms.
- **Configuration** describes the application solution: catalogs, documents, registers, forms, roles, modules, and other objects.
- **Infobase (IB)** contains application data and the configuration used by that database. Depending on the mode and development workflow, the configuration can be compared with the database configuration and changed separately.

Do not use these terms interchangeably. State which layer you mean.

## 3. Why it is designed this way

An application needs a reusable execution mechanism and a concrete domain model. The platform provides shared mechanisms, the configuration defines the structure of a particular solution, and the infobase is an instance of data and its state.

## 4. Diagnostic example

The task says: "After the 1C update, a document no longer opens."

Separate the hypotheses first:

1. The platform version changed and introduced an incompatibility.
2. The configuration was updated and an object, form, or module changed.
3. Data or permissions changed in the specific infobase.
4. The problem is local to the client, launch mode, or cache.

Do not update the platform and configuration at the same time. Otherwise, you cannot identify which change affected the result.

## 5. Practice

Use a training machine, not a production database:

1. Record the exact platform version from About or an available administrative source.
2. Find the configuration name and version in its properties or official interface.
3. Identify whether the infobase is file-based or client/server.
4. Create a copy of the training infobase.
5. Make a separate minimal configuration change and commit it to Git if the source is represented as text files.

Do not put a production infobase directory, dump, or user data into public Git.

## 6. Try it yourself

Create a three-row table: platform, configuration, infobase. For each row, state what it is, where its version/state can be found, and give an example of a change at that layer.

**Expected artifact:** environment-inventory.md with the exact platform version, configuration name, infobase type, and a note about what was verified and what remains unknown.

## 7. Check your understanding

1. Can the platform be updated without changing the configuration?
2. Is a "Sales Order" a platform object or configuration metadata?
3. Why is a copy of the infobase more important than backing up a single XML file before a data experiment?

<details><summary>Self-check answers</summary>

1. Yes. They are separate layers, although compatibility still needs to be checked.
2. It is an application-configuration metadata object supported by the platform.
3. An XML file does not contain the complete state of the infobase data.

</details>

## 8. Common failure modes

| Symptom | Likely cause | How to check |
|---|---|---|
| "Works in Designer, fails in Enterprise mode" | Different configuration/infobase versions or modes are being compared | Verify the database in use and its database configuration |
| Errors appeared after an update | Platform, compatibility mode, or configuration versions do not match | Record exact versions and the update log |
| Changes disappeared | The wrong source was edited or the authoritative copy was not saved | Verify paths, Git branch, and configuration before writing |

## 9. Next step

Continue with [metadata and configuration structure](02-metadata-object-model.md). You should first be able to distinguish the platform from the application model.

## 10. Sources

- [Official 1C:Enterprise platform portal](https://v8.1c.ru/).
- [1C:ITS information system](https://its.1c.ru/). Select documentation for the exact release installed in the training environment.

Status draft: this page defines a foundational model. Before marking it verified, compare its wording with the developer guide for a specific release.
