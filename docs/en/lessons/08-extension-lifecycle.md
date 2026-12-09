---
title: Configuration extensions: a safe development lifecycle
description: Select an extension point, minimize borrowing, and verify applicability to the target configuration.
level: advanced
track: advanced
requires:
  - 02-metadata-object-model
  - 04-bsl-module-context
platform_scope: 1C:Enterprise 8.x; capabilities depend on release and compatibility mode
last_verified: 2026-12-09
status: draft
---

# Configuration extensions: a safe development lifecycle

[🇷🇺 Russian](../../ru/lessons/08-extension-lifecycle.md) · [🇺🇦 Ukrainian](../../uk/lessons/08-extension-lifecycle.md) · [🇬🇧 English](08-extension-lifecycle.md)

## 1. Why this matters

You need to customize a standard configuration while preserving the ability to apply vendor updates. Direct changes to the main configuration can increase maintenance cost and complicate updates. An extension provides a separate customization mechanism, but it does not mean that every change can be made without modifying the main configuration.

## 2. What happens

An extension attaches to the main configuration and uses platform-supported mechanisms: borrowed objects, its own objects, method interceptors, and other supported extension points. Available capabilities depend on the platform release, compatibility mode, and the specific object.

## 3. Why it is designed this way

The main configuration remains the source of the original application model. An extension should add behavior with minimal coupling. The more copied methods and borrowed objects it contains, the greater the risk of conflict during a vendor update.

## 4. Case study: an additional tax ID validation

Before implementation:

1. Clarify the validation rule and its regulatory source.
2. Find an event or extension point where the required scenario can be intercepted safely.
3. Verify that the platform supports this type of interception.
4. Determine whether new attributes, forms, roles, or common modules are needed.
5. Check whether behavior changes during batch loading or data exchange.

Do not copy an entire method if a focused validation can be added through a supported extension point.

## 5. Practice

1. Record platform, main-configuration, and BSP versions.
2. Back up the training infobase.
3. Inspect the object and its existing extensions.
4. Keep the borrowed-object set minimal.
5. Implement the extension in an isolated copy.
6. Run structural validation.
7. Check applicability to the same main-configuration version.
8. Run scenarios in a training infobase.
9. Prepare an update and rollback plan.

## 6. Try it yourself

Add a required-field validation to a training configuration through an extension. Explain why the selected extension point is appropriate and what may happen after the main configuration is updated.

**Artifact:** `extension-decision.md` with versions, extension point, borrowed objects, limitations, and a test plan.

## 7. Check your understanding

1. Why does "the CFE file was created" not prove that it is applicable?
2. What benefit comes from minimizing borrowed objects?
3. What must be checked after updating the main configuration?

<details><summary>Self-check</summary>

An extension file can be structurally valid but not applicable to the target release. Borrowed objects increase coupling. After an update, recheck applicability, diagnose conflicts, and rerun the scenario tests.

</details>

## 8. Common failure modes

- **The extension point is unavailable:** check the release and alternatives; do not silently patch the main configuration.
- **The extension is not applicable:** inspect borrowed objects, compatibility, extension order, and main-configuration changes.
- **It works in a test but fails during data exchange:** account for alternate entry points, background jobs, and server-side scenarios.

## 9. Next step

See the [extension lifecycle skill](../../../skills/1c-extension-engineering/SKILL.md) and the [official platform documentation](https://its.1c.ru/).

## 10. Sources

- [Official Developer Guide](https://its.1c.ru/).
- [1C:Enterprise platform portal](https://v8.1c.ru/).

Status `draft`: this example is not tied to a particular standard configuration and is not a universal procedure for every release.
