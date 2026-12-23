---
name: github-actions
description: Write or fix GitHub Actions - workflow security, permissions, caching, required checks, failing or flaky runs. Use when editing .github/workflows, or when CI is red.
---

# GitHub Actions

If a run is failing, read `references/diagnose.md`. This page is for writing workflows.

## Security

- **Text from outside is code if you let it be.** `run: echo "${{ github.event.pull_request.title }}"` runs whatever the title says. Put it in `env:` and use `"$TITLE"`. The same goes for branch names, issue bodies and commit messages.
- **`pull_request_target` and `workflow_run` have secrets and write access.** Never check out, build or install a fork's code in them. Don't switch to them to make a fork's check pass. Run the untrusted part under `pull_request`, and treat anything it uploads as untrusted too. Since December 2026 GitHub blocks `pull_request_target` by default in public repos until an Actions event policy allows it, and `actions/checkout` v7 refuses fork code in both. Neither stops injection from `${{ }}`.
- Put `permissions: contents: read` at the top and widen it per job. Naming one permission sets all the rest to none.
- Pin third-party actions to a full commit SHA with the version in a comment. Tags can be moved. Let Dependabot bump them.
- Use OIDC for cloud access, limited to the repo and the branch or environment. No long-lived keys.
- Set `persist-credentials: false` on checkout unless the job pushes.
- Self-hosted runners and public repos don't mix.

## Required checks

| Situation | What happens |
|---|---|
| The workflow is skipped by `paths` or `branches` | The required check stays pending forever, and the PR can't merge |
| The job is skipped by `if` | It counts as passing, even though nothing ran |
| A matrix job is required | Its check name changes with the matrix |
| A merge queue is on | Checks need the `merge_group` trigger, or the queue stalls |

The way out is one final job that's the only required check:

```yaml
  ci-ok:
    if: always()
    needs: [lint, test]
    runs-on: ubuntu-latest
    steps:
      - if: contains(needs.*.result, 'failure') || contains(needs.*.result, 'cancelled')
        run: exit 1
```

A skipped job passes this gate. If a job must run, also check that its result is `success`.

## Speed and cost

- Set `timeout-minutes` on every job. The default is six hours.
- Cancel old runs with `concurrency` on pull requests. Never cancel a deploy halfway.
- Cache by lockfile hash, OS and tool version. Cache the package manager's store, and still run the frozen install.
- Order jobs so the fastest check that can fail runs first.
- Use a matrix only for versions you support.

## Traps

- `run` on Linux uses `bash -e` without `pipefail`, so `test | tee log` hides the failure. Setting `shell: bash` turns `pipefail` on.
- Pushes made with `GITHUB_TOKEN` don't trigger other workflows.
- Checkout fetches one commit. Tags and diffs against the base need `fetch-depth: 0`.
- `schedule` runs late, only on the default branch, and stops after 60 days without activity in a public repo.

Run `actionlint`, plus `zizmor` for security if it's available. Then prove the gate: push a branch that breaks a test and watch the required check go red.

Sources: [blocked by default](https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/), [secure use](https://docs.github.com/en/actions/reference/security/secure-use), [required checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks), [workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax).
