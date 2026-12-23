---
name: database-migrations
description: Change a live database schema without downtime or data loss - migrations, backfills, indexes, constraints, rollback. Use when writing or reviewing a migration. Details are for PostgreSQL.
---

# Database migrations

During a deploy, old and new code run at the same time against one schema. A migration is safe when both work at every step. Passing on an empty database shows neither the locks nor the backfill.

First find out the server version, the table's size and write rate, whether there are replicas, and whether the migration tool wraps each file in a transaction.

## Order

1. **Expand.** Add the new structure in a form old code can ignore.
2. **Write both,** from the application or a trigger.
3. **Backfill** in small transactions, walking a stable key. Record progress so it can resume. Never overwrite a newer value with the copied one: put the condition in the `UPDATE`.
4. **Verify** values, not only counts. Look for unmapped rows, duplicates, and rows where old and new disagree.
5. **Switch reads.** Watch it.
6. **Contract,** in a later deploy, once no old code or queued job uses the old structure. After this, going back means a restore.

State the point past which the application can't be rolled back.

## PostgreSQL traps

| Doing this | Watch for |
|---|---|
| Any `ALTER TABLE` | Even an instant change waits behind a long transaction, and every later query queues behind it. Set `lock_timeout` to a few seconds and retry. |
| `ADD COLUMN ... DEFAULT` | A constant default is instant from version 11. A volatile one, such as `random()` or `gen_random_uuid()`, rewrites the table. |
| `ALTER COLUMN TYPE` | Usually rewrites the table under an exclusive lock. Widening a `varchar`, or `varchar` to `text`, doesn't. |
| `CREATE INDEX` | Blocks writes for the whole build. Use `CONCURRENTLY`, which can't run inside a transaction. |
| A failed `CREATE INDEX CONCURRENTLY` | Leaves an invalid index behind. `IF NOT EXISTS` then skips the rebuild. Check `pg_index.indisvalid`, drop it and retry. |
| `ADD FOREIGN KEY` or `CHECK` | Scans under a lock. Add it `NOT VALID`, then `VALIDATE CONSTRAINT` separately. New rows are checked from the first step. |
| `SET NOT NULL` | Scans the table. From version 12 the scan is skipped if a validated `CHECK (col IS NOT NULL)` exists, and the check can be dropped afterwards. |
| `UNIQUE` | Find duplicates first. NULLs don't conflict unless you use `NULLS NOT DISTINCT` (version 15). Build the index concurrently, then attach it with `ADD CONSTRAINT ... USING INDEX`. |
| Renaming a column or table | Breaks the running version at once. Add, copy and drop instead. |

A large backfill also bloats the table and delays replicas. Pause between batches when replication lag grows.

## Deliver

The ordered steps, marking which can't run in a transaction. The lock each takes and for how long. The query that proves each step worked, the signal to stop on, and how to recover from a failure at each step. Say what wasn't rehearsed at real size.

Writing a migration isn't permission to run it on a shared database.

Sources: [ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html), [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html), [timeouts](https://www.postgresql.org/docs/current/runtime-config-client.html). Read the page for the installed version.
