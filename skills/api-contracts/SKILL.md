---
name: api-contracts
description: Design, change or test an API that others depend on - retries, idempotency, concurrent edits, pagination, errors, compatibility. Use for HTTP endpoints and webhooks, and before changing a published response.
---

# API contracts

The happy path is easy to agree on. A contract earns its name on retries, races and change.

## Writes

- **A timeout isn't a failure.** The server may have committed. Give callers a way to find out: an idempotency key, or an ID they choose.
- **Idempotency keys need rules:** scoped to the caller, how long they last, what a duplicate gets while the first is still running, and an error when the same key arrives with a different body. Store the key in the same transaction as the effect.
- **Two people edit one thing.** Either say last write wins, or require a version (`If-Match` with an ETag) and return 412 so the loser can keep their input.
- **Partial updates:** say what leaving a field out, sending `null` and sending an empty value each mean.
- **Long work** returns 202 and a status to poll. 202 means accepted, not done.

## Lists

Fix a sort order with a unique tie-breaker. Cap the page size from day one, because adding a cap later silently truncates existing callers. Prefer cursors to offsets, which skip and repeat rows as data changes. Check permissions on every page, since a cursor isn't authorization.

## Errors

A stable code for machines, a sentence for people, the field at fault, and whether retrying can help. Use one shape everywhere. Return 404, not 403, when the caller shouldn't learn that the thing exists.

## Changes that look safe and aren't

- a new enum value in a response, when a client's switch has no default
- a new required input, or a tighter check on an old one
- a changed default, sort order or rounding
- a field that was never null and now can be
- a number that outgrows 2^53 in JavaScript

A schema diff catches none of the behavior changes. Replay an old client's requests against the new server.

Read `references/testing.md` when testing an API.

**Reply:** the contract with a success, a failure and a retry example for each write, plus who breaks if it changes.

Sources: [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), [AIP-180](https://google.aip.dev/180).
