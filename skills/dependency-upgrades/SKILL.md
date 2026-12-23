---
name: dependency-upgrades
description: Upgrade, replace, add or audit dependencies - breaking changes, peer conflicts, lockfiles, vulnerability reports, supply-chain risk. Use for version bumps, npm audit output, or choosing whether to add a package.
---

# Dependency upgrades

Compiling proves the types still line up. Upgrades break on what types don't show: defaults, parsing, time zones, ordering, caching.

## Upgrade

1. Take the installed version from the lockfile, not the range in the manifest.
2. Read the changelog and migration guide for every major version you cross. List which changes touch code you have, with a search for each.
3. Move the smallest set that works together: the framework, its plugins, its types, the runtime it needs.
4. Go one major at a time when there's a codemod for each. Run it alone, commit, read the diff, then fix by hand in another commit.
5. Capture behavior before and after on what the package does for you: the parsed output, the generated SQL, the rendered page.
6. Finish with a frozen install from clean (`npm ci`, `pnpm i --frozen-lockfile`), a production build, and a start. The dev server loads things differently.

`--force`, `--legacy-peer-deps` and overrides turn off the warning, not the problem. If you need one, write down why and what will let you remove it.

A lockfile diff far bigger than the bump means something else moved. Find out what.

If the package writes files, rows or queue messages, check whether the old version can read what the new one wrote. If it can't, reverting the code won't undo it.

## Audit

A count of advisories isn't a risk. For each one:

- Is the affected version the one installed, and through which direct dependency?
- Does your code reach the vulnerable part with outside input? "No path found" is unknown, not safe.
- Does it run in production, or in a build that holds secrets? Dev dependencies run in CI with tokens.
- Fix it by bumping the direct parent. Override the child only if there's no such version.

`npm audit fix` changes the lockfile, and `--force` installs breaking majors. Neither is a report.

## Add

Ask whether 20 lines would do. Then look at the exact name (typosquats are one letter off, and models invent packages that someone then registers), who publishes it, install scripts, how many packages come with it, the license, and its size in the browser. Wait a few days on brand-new releases, since most hijacked ones are caught within days. Turn install scripts off by default where the package manager allows it.

**Reply:** from and to, the breaking changes that applied and how each was handled, what you ran, and whether it can be reverted.

Sources: [npm ci](https://docs.npmjs.com/cli/commands/npm-ci), [OSV](https://osv.dev/).
