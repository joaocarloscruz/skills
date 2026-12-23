# Skills

Twenty skills for coding agents. Each one holds what's easy to get wrong in one area: the lock a migration takes, the required check that passes without running, the test that looks once instead of waiting. The general advice a good model already follows is left out.

They work in Claude Code, Codex, Cursor and anything else that reads the [Agent Skills](https://agentskills.io) format. How to run a task (plan, build, prove, ship) is a separate plugin, [jstack](https://github.com/joaocarloscruz/jstack).

## Install

Claude Code, as a plugin that updates:

```bash
claude plugin marketplace add joaocarloscruz/skills
claude plugin install jskills@jskills
```

Any other agent, or only some of the skills, on Windows, macOS or Linux:

```bash
npx skills add joaocarloscruz/skills
npx skills add joaocarloscruz/skills --skill sql --skill react
```

The agent loads a skill when the request fits. Use one of the two ways, not both, or each skill shows up twice.

## The skills

### Data

| Skill | What it covers |
|---|---|
| [database-migrations](skills/database-migrations/SKILL.md) | Changing a live PostgreSQL schema: which statements lock, backfills, the point of no return |
| [sql](skills/sql/SKILL.md) | Queries that return a believable wrong number, and how to catch them |
| [data-pipelines](skills/data-pipelines/SKILL.md) | Crash windows, duplicates, late data, backfills |

### Interfaces

| Skill | What it covers |
|---|---|
| [api-contracts](skills/api-contracts/SKILL.md) | Retries, idempotency keys, concurrent edits, pagination, changes that look safe |
| [cli-contracts](skills/cli-contracts/SKILL.md) | stdout, exit codes, prompts without a terminal, subprocess traps on Linux and Windows |
| [agent-tools](skills/agent-tools/SKILL.md) | Tools and MCP servers a model can use correctly |

### Frontend

| Skill | What it covers |
|---|---|
| [ui-design](skills/ui-design/SKILL.md) | Design that doesn't look like every other generated page |
| [react](skills/react/SKILL.md) | State, effects, races, server and client boundaries, waterfalls |
| [accessibility](skills/accessibility/SKILL.md) | WCAG 2.2 AA: the task to do and the numbers people get wrong |
| [playwright](skills/playwright/SKILL.md) | Browser tests that wait for the right thing |

### Running it

| Skill | What it covers |
|---|---|
| [containers](skills/containers/SKILL.md) | Layers, secrets, signals, probes |
| [github-actions](skills/github-actions/SKILL.md) | Injection, permissions, required checks that pass without running |
| [observability](skills/observability/SKILL.md) | Percentiles, cardinality, alerts worth waking up for |
| [performance](skills/performance/SKILL.md) | Benchmarks that measure what you think they do |
| [incidents](skills/incidents/SKILL.md) | Mitigate first, and what to check before each move |

### Keeping it healthy

| Skill | What it covers |
|---|---|
| [security-review](skills/security-review/SKILL.md) | Authorization first, then what really protects each sink |
| [dependency-upgrades](skills/dependency-upgrades/SKILL.md) | Upgrading, auditing and adding packages |
| [releases](skills/releases/SKILL.md) | Publishing, and recovering when it half-fails |
| [git-conflicts](skills/git-conflicts/SKILL.md) | Which side is "ours" in a rebase, and the conflicts git misses |
| [ai-evals](skills/ai-evals/SKILL.md) | Finding out whether a prompt, model, skill or RAG change helped |

## Do they help?

A little, so far. In December 2026 I ran 10 tasks that fit a skill on Claude Sonnet, two of them also on Haiku, once with these skills and once without.

- The answers were mostly the same. The models already knew the lock, the race and the swapped "ours".
- One answer was better with the skill: it warned that GitHub now blocks `pull_request_target` by default in public repos. That's newer than what the model knows.
- Skills often didn't load for short questions. Sonnet loaded one in 4 of the 10, Haiku in none of 2.

One run each is too few to prove much. It does say where to spend effort: on facts that changed recently, and on your own systems.

## Changing them

One folder per skill, with everything every run needs in `SKILL.md`. Material only some runs need goes in `references/`, with a line in `SKILL.md` saying when to read it.

A line stays only if it changes what the agent does. To find out, run a real task in a fresh session with the skill and one without. If both come out the same, cut the line or find a harder task. Facts that depend on a version link to the primary source.

```bash
python scripts/check.py
python -m unittest discover -s tests
```

The first checks names, links and size. It can't tell whether a skill helps.

Claude Code caches the plugin by version, so bump `version` in `.claude-plugin/plugin.json` when you want a change to reach it.

## Credits

The text is original. The approach comes from [mattpocock/skills](https://github.com/mattpocock/skills) (write for the agent, prune what it already does), [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (coverage by engineering area), [anthropics/skills](https://github.com/anthropics/skills) (progressive disclosure) and [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) (React). Each skill links the documentation it relies on.

MIT License.
