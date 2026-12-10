# 1C:Enterprise learning curriculum

[Русский](../../README.md) · [Українська](../../README.uk.md) · [English](../../README.en.md)

This curriculum moves from platform fundamentals to engineering work on application configurations. Keep the platform, configuration, and infobase concepts distinct. Verify BSP, ERP, Trade Management, and other configuration-specific behavior separately.

## Beginner track

Goal: independently build a small piece of application functionality.

1. Environment, platform, configuration, and infobase.
2. Metadata objects and data types.
3. BSL fundamentals and execution context.
4. Queries, parameters, filters, and joins.
5. Managed forms and client/server interaction.
6. Documents, registers, and posting.

## Advanced track

Goal: implement functionality while controlling data integrity and performance.

1. Query grain, cardinality, and virtual tables.
2. Transactions, managed locks, and concurrent operations.
3. Data Composition System.
4. Standard Subsystems Library and its APIs.
5. Extensions and update lifecycle.
6. HTTP/API, timeouts, retries, and idempotency.
7. Static analysis, testing, and change verification.

## Professional track

Goal: investigate and maintain a system.

1. Architecture discovery and dependency mapping.
2. Performance, locks, and background execution.
3. Access rights and trust boundaries.
4. Integrations and failure recovery.
5. CI/CD, releases, migrations, and rollback.
6. Technical debt and observability.

## Practice

The end-to-end "Requests and Warehouse" project covers catalogs, requests, inventory movements, reporting, and integrations. The [warehouse lab](../../labs/stock-control/README.md) contains synthetic data and expected results.

## Detailed lessons

All ten lessons are available in the [English index](LESSONS.md). Agent Skills are maintained separately in [1C-Agent-Skills](https://github.com/fluffymarcel/1C-Agent-Skills).

## Verification

Keep confirmed facts, assumptions, static-analysis findings, and real-infobase test results separate. Fixture validation is not a substitute for testing in 1C.
