# 1C:Enterprise learning curriculum

[🇷🇺 Русский](../../README.md) · [🇺🇦 Українська](../../README.uk.md) · [🇬🇧 English](../../README.en.md)

This curriculum takes learners from platform fundamentals to engineering work on real configurations. Keep the platform, application configuration, and infobase concepts distinct. Verify BSP, ERP, Trade Management, and other configuration-specific behavior separately.

## Beginner track

Goal: independently build a small piece of application functionality.

1. Environment, platform, configuration, and infobase.
2. Metadata objects and data types.
3. BSL fundamentals and execution context.
4. Queries, parameters, filters, and joins.
5. Managed forms and client/server interaction.
6. Documents, registers, and posting.

Outcome: a small accounting workflow with a metadata model, validations, Git source control, and a test plan.

## Advanced track

Goal: implement functionality while controlling data integrity and performance.

1. Query grain, cardinality, and virtual tables.
2. Transactions, managed locks, and concurrent operations.
3. Data Composition System.
4. Standard Subsystems Library and actual API contracts.
5. Extensions and update lifecycle.
6. HTTP/API, timeouts, retries, and idempotency.
7. Static analysis, testing, and change verification.

Outcome: an extension to a standard configuration, a report, and an integration with acceptance criteria and verification evidence.

## Professional track

Goal: investigate and maintain a system, not merely add forms and procedures.

1. Architecture discovery and dependency mapping.
2. Performance, lock, and background execution diagnostics.
3. Access rights, roles, privileges, and trust boundaries.
4. Integration architecture and failure recovery.
5. CI/CD, release management, migrations, and rollback.
6. Technical debt, observability, and handover.

Outcome: an engineering report with an architecture map, risks, evidence, a change plan, and recovery plan.

## Practice

The end-to-end "Requests and Warehouse" project covers catalogs, requests, inventory movements, reporting, external integrations, and quality gates.

The [first complete lab](../../labs/stock-control/README.md) contains synthetic opening balances, receipts, shipments, expected totals, a concurrency scenario, and idempotency cases.

## Detailed lessons

The first six lessons are translated: [Platform](lessons/01-platform-vs-configuration.md), [Metadata](lessons/02-metadata-object-model.md), [Queries](lessons/03-query-grain-and-joins.md), [BSL](lessons/04-bsl-module-context.md), [Transactions](lessons/05-transactions-locks.md), and [Testing](lessons/06-test-engineering.md). The remaining four are currently available in the [Russian source version](LESSONS.md). The [Agent Skills catalog](../../skills/README.md) is also currently in Russian.

## Verification

Keep confirmed facts, assumptions, static-analysis findings, and real-infobase test results separate. The status draft does not mean an example has been executed on the platform. Fixture validation is not a substitute for testing in 1C.
