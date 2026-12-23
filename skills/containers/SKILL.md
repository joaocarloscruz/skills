---
name: containers
description: Write or fix Dockerfiles, Compose files and Kubernetes probes - image size, build secrets, non-root, signals, health checks. Use when containerizing an app, or when a container won't start, stop or stay healthy.
---

# Containers

An image that builds isn't one that runs. Test it with the user, limits and read-only settings it gets in production.

## Build

- Copy the lockfile, install, then copy the source. The other order reinstalls on every edit.
- Use multiple stages: build tools in the first, only the result in the last.
- **A deleted secret is still in its layer.** Build arguments show in `docker history`. Use `RUN --mount=type=secret`.
- Write the `.dockerignore` first: `.git`, `.env`, `node_modules`, build output.
- Pin the base by version, and by digest if you need the same bytes twice. Rebuild regularly, because a pin also freezes the vulnerabilities.
- Alpine uses musl. Native Python and Node modules may compile from source or misbehave, and `slim` avoids that.
- An image built on an ARM Mac won't run on an x86 server. Build with `--platform`, and start it on that platform too.

## Run

- **Signals.** `CMD npm start` or a shell-form `CMD` puts a shell at PID 1, and it may not pass on `SIGTERM`. The app gets killed after 10 seconds in the middle of a request. Use `CMD ["node", "server.js"]`, and end wrapper scripts with `exec "$@"`. PID 1 also ignores `SIGTERM` unless the app handles it.
- Create a user and switch to it. Mounted volumes keep their own ownership, so test the writes.
- Listen on `0.0.0.0`. `localhost` inside a container can't be reached from outside.
- Tell the runtime about the memory limit. Exit code 137 usually means the kernel killed it for memory.
- Log to stdout. Take config from the environment, at run time.

## Health

- **Liveness restarts, readiness removes from traffic.** A liveness probe that checks the database restarts every healthy copy when the database blinks. Liveness only asks "is this process stuck?"
- Slow starters need a startup probe, not a long liveness delay.
- On shutdown, traffic keeps arriving for a few seconds after `SIGTERM`. Fail readiness, keep serving briefly, then drain.
- In Compose, `depends_on` waits for start, not for ready. Use `condition: service_healthy`, and reconnect in the app anyway, since the database can restart later.
- Kubernetes ignores the Dockerfile's `HEALTHCHECK`.

## Prove it

Build from a clean checkout. Run it as production does (`--read-only`, the memory limit, the real user). Hit it. Run `docker stop` during a request, and check that the request finishes and the exit is quick. Restart the database under it. Look through `docker history` for secrets.

Sources: [build secrets](https://docs.docker.com/build/building/secrets/), [Dockerfile reference](https://docs.docker.com/reference/dockerfile/), [probes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/).
