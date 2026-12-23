---
name: security-review
description: Find exploitable flaws in code or a design - authorization, tenant isolation, injection, SSRF, file access, secrets, races. Use when reviewing security, or when code handles logins, permissions, uploads, webhooks, URLs or user-supplied IDs.
---

# Security review

A finding is a path: input an attacker controls, the check that's missing, and what they get. A scary function with no reachable input is a lead. Mark which you have.

## Where the real bugs are

**Authorization, first and longest.** Scanners can't find these.

- For every ID the client sends, find the line that checks this user may use this object. Random IDs and hidden buttons aren't checks.
- Follow every caller of the shared helper. One guarded route says nothing about the others.
- Try, with two users in two tenants: read, update, delete, then the side doors, which are search, counts, exports, downloads, file links, websockets and background jobs.
- A background job runs with the service's rights. Does it recheck the user who asked?
- Does the cache key include everything the permission depends on? A guarded query doesn't protect a cache hit.
- Can an update set `role`, `owner_id` or `price` because the whole body is passed through?
- After removal from a team, do old sessions, links and tokens still work?

**Where input lands:**

| Sink | What actually protects it |
|---|---|
| SQL | Parameters for values, an allow-list for column and table names |
| Shell | An argument array and no shell, plus `--` before user values so they can't become options |
| File path | Resolve it, symlinks included, then check it's inside the folder. A prefix match lets `/data-old` pass for `/data` |
| Server-side fetch | Allow-list hosts. Check the resolved IP, connect to that same IP, and recheck on every redirect. Block private and metadata addresses |
| HTML | The framework's escaping. Look for the ways around it: raw HTML, `javascript:` URLs, markdown |
| Redirect after login | Relative paths only. `//evil.com` is a full URL |
| Webhook | Verify the signature on the raw body, compare in constant time, reject old timestamps and repeats |

**Races on limits.** Balance, coupon, quota, one-time code. Reading and then writing lets two requests both pass. The database has to enforce it.

**Failing open.** What happens when the auth service times out, the config is missing or the parser throws?

**Secrets.** Check the history as well as the tree, client bundles, logs, error pages and CI output. A leaked one gets rotated. Deleting it isn't enough.

## Prove it

Reproduce it with the least harm, on a local or test copy you're allowed to touch: two throwaway users, one harmless request. If you can't run it, say what would confirm it.

**Reply:** findings by what an attacker gains, each with the path, what they need first, the file and line of the missing check, and the fix at the right layer. List hardening ideas separately, and name what you didn't look at.

Sources: [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [OWASP SSRF](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html).
