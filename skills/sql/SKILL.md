---
name: sql
description: Write or check SQL and data analysis so the numbers are right - joins, aggregates, NULLs, time windows, rates. Use for any query or dataset question where a wrong total would go unnoticed.
---

# SQL

Wrong SQL usually runs fine and returns a believable number. The work is proving the number.

1. **Say what one row of the result is** before writing anything: "one row per customer per month". Say it for every table you join too, and check the key is unique with a query. Column names lie.
2. **Aggregate before you join.** Joining orders to both lines and payments multiplies each amount. `DISTINCT` hides that without fixing it.
3. **Build in steps** with CTEs, and check the row count after each join against what you expected.
4. **Tie out the total** against an independent source: the raw table, a finance report, another grouping.
5. **Look at real values** for enums, dates and blanks before filtering on them.

## Traps

- `NOT IN (subquery)` returns nothing if the subquery holds one NULL. Use `NOT EXISTS`.
- A `WHERE` on the right-hand table turns a `LEFT JOIN` into an inner join. Put the condition in the `ON`.
- `COUNT(*)` counts unmatched outer rows. `COUNT(child.id)` doesn't.
- `SUM` over no rows is NULL. Make it zero only if zero is true.
- Integer division truncates in PostgreSQL, SQL Server and SQLite. Decide what a zero denominator returns.
- `BETWEEN` on timestamps includes the end instant and misses the rest of that day. Use `>= start AND < next_start`.
- A local day isn't always 24 hours. Compute the boundaries in the named time zone, then convert them.
- "Latest row per X" and pagination need a tie-breaker in the sort.
- An average of averages isn't the average. Sum the numerators and the denominators.
- The newest period is usually incomplete. Don't compare it with full ones.
- `EXPLAIN ANALYZE` runs the statement, writes included. `LIMIT` doesn't stop an upstream sort or scan.

Bind values as parameters. Allow-list table and column names. Run nothing that writes without being asked to.

Read `references/query-correctness.md` for worked examples. Read `references/analysis.md` when you're analyzing a dataset, comparing groups or building a prediction.

**Reply:** the query, what one row means, the assumptions, and the checks you ran with their results.
