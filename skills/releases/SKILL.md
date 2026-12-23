---
name: releases
description: Publish a version safely - packages, binaries, tags, changelogs, staged rollouts, and recovering when a publish half-fails. Use when preparing or publishing a release, or when a release went wrong partway.
---

# Releases

Most registries never let you replace a version. Do everything that can be undone first, and publish last.

"Prepare a release" isn't permission to publish it.

## Before

1. **Read the diff since the last tag,** not only the commit titles. Look for removed exports, changed defaults, raised minimum versions and new required config. That decides the version number.
2. **Build from a clean checkout of the tagged commit.** Write down the commit, the file names and their hashes.
3. **Test the package, not the source.** Pack it, install it in an empty project, and use it the way a customer would. This catches missing files, wrong `exports` and missing types. List the contents and look for secrets and test data.
4. **Test the upgrade** from the previous version with real-looking data, then the way back.
5. **Write notes for the person upgrading:** what they'll notice, what they must do, what's broken. Commit titles aren't release notes.

## Publish

- Ship the files you tested. A rebuild of the same commit can differ.
- Look at what's already on the registry and at the existing tags first.
- Send it to a small group first: a `next` tag, a percentage, one region. Write down in advance the number that stops it.
- On GitHub, attach every file to a draft, then publish. With immutable releases on, you can't add one later.
- Publish from CI with trusted publishing, so there's no token to steal. On npm that adds provenance by itself, and `npm stage publish` holds the version until a maintainer approves it with 2FA. npm stops accepting access tokens for direct publishing in January 2027.

## When it half-fails

Look at the registry before you retry anything.

| You find | Do |
|---|---|
| The upload timed out | Compare hashes. It may have worked |
| Some packages or platforms published | Publish only the missing ones, from the same build |
| The version exists with different contents | Stop. Use a new version |
| It's published and broken | Move `latest` back, deprecate the version with a message, ship a fix. Don't unpublish, because people have it locked |
| The rollback crosses a migration | Old code may not read the new data. Decide whether to go forward before touching anything |

Never move a tag that's been pushed.

## After

Install it from the public registry on a clean machine. Watch the error rate by version. Keep the last good version ready until you'd no longer go back.

Sources: [immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases), [npm trusted publishing](https://docs.npmjs.com/trusted-publishers), [npm staged publishing](https://docs.npmjs.com/staged-publishing).
