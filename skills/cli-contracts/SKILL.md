---
name: cli-contracts
description: Design or test a command-line tool so scripts and agents can rely on it - exit codes, stdout and stderr, prompts, signals, packaging. Use when building or testing a CLI, or spawning subprocesses.
---

# CLI contracts

A CLI has two users, a person at a terminal and a script. The script can't see a spinner or answer a prompt.

## Behavior

- **stdout is the result, stderr is everything else.** `tool --json | jq` must work with warnings on.
- **Exit codes:** 0 worked, 1 failed, 2 used wrong. A partial failure isn't 0.
- **No terminal, no prompt.** When stdin isn't a TTY, take the documented default or fail with the flag to pass. Never hang.
- Drop color and animation when stdout isn't a TTY, or when `NO_COLOR` is set.
- `--` ends options, so a file called `-rf` works. `-` means stdin.
- Settings: flag, then environment, then project file, then user file. Offer a way to print what was used and from where.
- Destructive commands have `--dry-run`, and it uses the same code path up to the write.
- Write to a temp file beside the target, then rename it. Ctrl+C never leaves half a file.
- Errors say what was wrong and what to type instead.
- Secrets come from the environment or stdin. Arguments show in `ps` and in shell history.
- `--json` output is an API. Add fields, don't rename them.

## Test it as installed

Calling `main()` can't catch a missing file in the package, a bad shebang or a wrong exit code. Build it, install it somewhere clean, and run it from another folder. Print the resolved path, so an older global install can't pass for it.

Cover: no arguments, `--help`, a bad flag, a missing file, a path with spaces and Unicode, closed stdin, output piped to `head` (a broken pipe isn't a crash), Ctrl+C partway through, a read-only folder, and running it twice.

## Subprocess traps

- Read stdout and stderr at the same time. Waiting for exit first deadlocks once a pipe fills up.
- Pass arguments as an array, never a shell string. On Windows, `npm` and `npx` are `.cmd` files and Node won't spawn them without a shell, so call the JS entry point with `node` instead.
- A timeout has to kill the whole process tree. Killing the wrapper leaves the child holding the port. In Python, `communicate(timeout=)` raises but doesn't kill.
- An empty `env` breaks Windows, which needs `SystemRoot` and `PATH`. Start from the real environment and override.
- Signals differ by OS. On Windows, `SIGTERM` is an immediate kill with no clean-up.
- Use a pseudo-terminal only to test terminal behavior.

Sources: [Python subprocess](https://docs.python.org/3/library/subprocess.html), [Node child_process](https://nodejs.org/api/child_process.html), [clig.dev](https://clig.dev/).
