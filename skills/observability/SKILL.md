---
name: observability
description: Add logs, metrics, traces and alerts that answer real questions - cardinality, percentiles, sampling, SLOs, noisy alerts. Use when instrumenting a service or fixing alerts nobody trusts.
---

# Observability

Start from a question someone will ask at 3 am: "who's affected, since when, and what changed?" Add the signal that answers it. Skip the ones that answer nothing.

## Say what one count means

One user request that retries three times is one outcome and three attempts. Decide which you're counting, and never divide one by the other. Write down where the timer starts and stops, the unit, and what counts as a failure. Look at whether timeouts and cancellations are in there.

## Metrics

- Counters for events, histograms for durations. **You can't average percentiles.** Add up histogram buckets across servers, then take the percentile.
- Put bucket edges around the number you care about. If the target is 300 ms, you need an edge at 300.
- **Labels multiply.** Routes × statuses × servers × buckets is the number of series. Use the route template (`/users/:id`), never a raw path, user ID or error message. Those go in logs and traces.
- Watch the age of the oldest item in a queue, not only its length.

## Logs

One structured event per unit of work, with everything about it on one line, beats ten lines of narration. Include the trace ID, the user or tenant ID, the outcome and the duration. Log an error once, where it's handled. Keep out tokens, passwords and request bodies by allow-listing fields.

## Traces

Carry the context through queues and scheduled jobs, or the trace ends at the first one. A batch with many causes gets links, not one parent. If you sample, keep errors and slow requests, and don't compute rates from what's left.

## Alerts

- Page on what users feel: errors, slowness, stale data. High CPU isn't a page.
- Every page needs an action. If nobody would get up for it, it's a ticket.
- For an SLO, alert on how fast the error budget burns, over a long window and a short one together. The long one filters blips, and the short one clears it once it's fixed.
- At low traffic, one failure is 50%. Use a longer window, a minimum count, or a synthetic check that's kept apart from user numbers.
- **No data isn't healthy.** Alert when the metric goes missing.

## Prove it

Cause the failure and watch the alert fire, then clear. Find that one request from the alert alone, without knowing where to look. Take the collector down, and check the app stays up and doesn't grow in memory.

Sources: [Prometheus histograms](https://prometheus.io/docs/practices/histograms/), [SLO alerting](https://sre.google/workbook/alerting-on-slos/), [OpenTelemetry conventions](https://opentelemetry.io/docs/specs/semconv/).
