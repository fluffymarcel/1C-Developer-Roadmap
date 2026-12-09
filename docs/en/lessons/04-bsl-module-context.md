---
title: BSL module type, execution context, and responsibility boundaries
description: Determine a BSL module's execution context and keep server-side work out of client handlers.
level: beginner
track: beginner
requires:
  - 01-platform-vs-configuration
  - 02-metadata-object-model
platform_scope: Managed application; record the exact platform release in the exercise
last_verified: 2026-12-09
status: draft
---

# BSL module type, execution context, and responsibility boundaries

[🇷🇺 Russian](../../ru/lessons/04-bsl-module-context.md) · [🇺🇦 Ukrainian](../../uk/lessons/04-bsl-module-context.md) · [🇬🇧 English](04-bsl-module-context.md)

## 1. Why this matters

A form button must validate input and write a document. A beginner puts the entire algorithm in the button handler, then gets a context error when accessing data. The problem is not always syntax: the code may be placed at the wrong execution layer.

## 2. What happens

In BSL, the procedure text is only part of the picture. You also need to know the module type, common-module properties, and compilation directives. A form module may contain client and server sections, while an object module executes in a different context. Common modules can have different availability properties.

## 3. Why it is designed this way

The platform separates the user interface from server operations. The client handles user interaction; the server context provides access to infobase objects and business operations in the appropriate environment. Exact restrictions depend on module type, its properties, and application mode.

## 4. Case study: the "Post order" button

A naive algorithm:

1. the button handler reads form values;
2. it creates a register query;
3. it checks the balance;
4. it writes the document;
5. it displays a message.

Separate responsibilities before implementation:

- the UI handler receives the command and performs initial input validation;
- a server operation receives the required parameters;
- business logic checks invariants and writes data within an appropriate transaction boundary;
- the user receives a result and a clear error without internal secrets.

Do not copy this list as a universal template. Placement depends on the object's lifecycle and the configuration architecture.

## 5. Practice

1. Open a training form and locate the command handler.
2. Identify the module type and context of each handler.
3. Find server calls and exported procedures.
4. Draw the parameter flow.
5. Separate the UI message from the business-invariant check.
6. Check for unnecessary repeated server calls.

## 6. Try it yourself

A form calls a function that reads a register and changes a document. Split it into a UI layer and a server operation. Specify which data must pass between the layers and why.

**Artifact:** a call diagram and two small modules or code fragments with their contexts identified.

## 7. Check your understanding

1. Why can't you determine context from a procedure name alone?
2. What happens if you add `&AtClient` to a module where that directive is not allowed?
3. Why should you avoid sending an entire form or a large dataset to the server when only two values are needed?

<details><summary>Self-check</summary>

Use the module type, common-module properties, and documented context restrictions to answer. Also consider the size of transferred data and whether the required operation is available in that context.

</details>

## 8. Common problems

- **A method is unavailable:** check export status, common-module properties, module type, and context.
- **Data access is unavailable:** identify where the code runs and move the responsibility, not just one line, to an allowed server-side layer.
- **Too many network delays:** check the number of calls and argument sizes.

## 9. Next step

Related topics: [metadata](02-metadata-object-model.md), [posting and transactions](05-transactions-locks.md), and [BSL engineering checks](../../../skills/1c-bsl-engineering/SKILL.md).

## 10. Sources

- [1C:Enterprise Developer Guide](https://its.1c.ru/).
- [1C development standards and methodologies](https://its.1c.ru/). Select the available section and edition for the relevant configuration.

Status `draft`: the context example needs to be checked on the installed release and the specific module type.
