---
name: incidents
description: Handle something broken in production right now, or write it up afterwards - mitigation, rollback decisions, status updates, postmortems. Use for outages, bad deploys and data problems affecting users.
---

# Incidents

Stop the damage first. You don't need the cause to do that.

## First minutes

1. **Who's affected, how badly, since when.** Look at the user's side, not the dashboard's.
2. **What changed just before?** Deploys, flags, config, migrations, certificates, a provider, a traffic spike.
3. **Is it getting worse, or destroying data?** If it's writing bad data, stop the writes before anything else.
4. Start a timeline. Put a time on everything, and keep what you saw apart from what you think.

## Pick a mitigation

Prefer what you can undo: turn a flag off, roll back, shed load, fail over.

| Move | Check first |
|---|---|
| Roll back | Can the old code read what the new code wrote, and does it match the current schema? |
| Restart | You lose memory and threads. Take a dump if it costs seconds. A cold cache can make it worse |
| Add servers | Is the database the bottleneck? More servers mean more connections to it |
| Raise retries or timeouts | Usually feeds the overload. Lower them and shed load |
| Fail over | Is the other side current, and can it take all the load? |
| Fix forward | Only when it's small, understood, and faster than going back |

Make one change at a time. Before each, write what you expect to see and by when, and how to undo it. If a command times out, look at the state before running it again. Two failovers are worse than none.

Anything that touches production waits for the person in charge to say yes, unless they've already said so. Put the exact command in front of them.

## Is it over?

Check the user's journey, not process health. Then the backlog: queued jobs, retries about to arrive at once, stale caches, bad rows already written. "Up but not caught up" is partly recovered, so say that.

## Updates

What users see, what's being done, when the next update comes. No guesses at the cause. Draft them. Send them only through a channel you've been told to use.

## Afterwards

Write it within a few days, about the system and not the person: impact in numbers, the timeline, how it was found and why not sooner, what made it possible, what made it worse, what went well by luck. "Human error" is where the questions start. A few actions that would have prevented it or halved it, each with an owner, beat twenty that nobody will do.

Source: [Google SRE incident response](https://sre.google/workbook/incident-response/).
