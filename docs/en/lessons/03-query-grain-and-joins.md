---
title: 1C queries: result grain, joins, and duplicated totals
description: Verify query correctness through row grain, join cardinality, and control totals.
level: intermediate
track: advanced
requires:
  - 02-metadata-object-model
platform_scope: 1C:Enterprise 8.x query language; verify syntax on the target release
last_verified: 2026-12-09
status: draft
---

# 1C queries: result grain, joins, and duplicated totals

[🇷🇺 Russian](../../ru/lessons/03-query-grain-and-joins.md) · [🇺🇦 Ukrainian](../../uk/lessons/03-query-grain-and-joins.md) · [🇬🇧 English](03-query-grain-and-joins.md)

## 1. Why this matters

A report's sales total triples after a join to product characteristics is added. The query runs and its syntax is valid, but the total is wrong. This is a common case where the main issue is cardinality, not syntax.

## 2. What happens

Before the join, one result row may represent one sales line. After joining a table that contains three characteristics for that line, each row is multiplied by three.

**Result grain** is the meaning of one result row: a document, document line, product, or product+warehouse+period, for example. Do not begin optimization until you can describe the grain in plain language.

## 3. Why it happens

A join preserves row matches between sources. If the join key is not unique on the right side, one row on the left can match several rows on the right. SUM then aggregates the multiplied dataset. DISTINCT is not a universal fix: it can remove legitimate different rows, or fail to remove duplicates when other columns differ.

## 4. Minimal example

Source data:

| Sale | Product | Amount |
|---|---|---:|
| S-01 | T-01 | 100 |

Characteristics:

| Product | Characteristic |
|---|---|
| T-01 | Red |
| T-01 | Large |
| T-01 | Gift-wrapped |

If the tables are joined by product and the amount is aggregated afterward, the result contains three rows of 100. The report may show 300 instead of 100.

This is a relational demonstration. Verify the exact table/register structure and virtual-table syntax in your configuration.

## 5. Practice

1. Write down the grain of each side of the join.
2. Check whether the right-side join key is unique.
3. Count rows before and after every join.
4. Compare a control total with the source before the problematic join.
5. Choose a correct solution: pre-aggregation, selecting one relevant record, a separate dataset, or another domain-correct approach.
6. Test boundary cases: no characteristic, multiple characteristics, duplicate relationships, and an empty period.
7. Measure performance only after semantic correctness has been restored.

## 6. Try it yourself

Add two characteristic rows to the original sale. Count rows and calculate totals before and after the join. Propose two solutions and explain which one preserves the domain meaning.

**Expected artifact:** query-analysis.md with grain, join keys, row counts, control total, and selected solution.

## 7. Check your understanding

1. Why does a one-to-many join change the number of rows?
2. Why does DISTINCT not always fix duplicated totals?
3. How can you prove that an optimized report is faster without changing its meaning?

<details><summary>Self-check answers</summary>

1. One row on the left has several matches on the right.
2. Rows with different fields may remain duplicated, while removing distinct rows can hide valid data.
3. Compare control results, row counts, parameters, data volume, and repeated timings in a comparable environment.

</details>

## 8. Common failure modes

- **The total increased:** check cardinality and grain.
- **The total decreased:** check filters, join type, and WHERE conditions.
- **No rows returned:** check NULL/empty values, parameters, and period.
- **The query became slower:** compare intermediate datasets, indexes, selectivity, and the query plan using an available tool.

## 9. Next step

Next, study register virtual tables and their parameters. Review the period, point-in-time slice, filters, and total semantics separately.

[Lesson index](../LESSONS.md)

## 10. Sources

- [1C:Enterprise Developer Guide](https://its.1c.ru/).
- [BSL Language Server documentation](https://1c-syntax.github.io/bsl-language-server/). Static diagnostics do not prove accounting semantics.

Status draft: the duplication example is valid at the relational-model level, but 1C query syntax and performance have not been tested on a specific release.
