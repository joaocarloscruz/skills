---
name: performance
description: Measure speed honestly and find what's slow - benchmarks, load tests, profiles, tail latency, memory. Use before claiming something got faster, when writing a benchmark or load test, or when results are noisy.
---

# Performance

The common failure isn't a slow fix. It's a number that measured something else.

## Before measuring

Write down the operation, the metric (p95, not the average), the data size and the number you need. Then run the unchanged code twice and compare the two. That difference is your noise. An improvement smaller than it doesn't exist.

## Traps

- **Closed load hides overload.** Fifty clients that each wait for an answer slow down along with the server. If real traffic keeps coming regardless, use a fixed arrival rate and report what was offered as well as what finished.
- **Dropped requests improve p99.** Report errors, timeouts and throughput beside latency.
- **One hot key** never misses the cache. Use realistic keys and sizes.
- **Warm against cold.** Warming up is right for steady state and wrong for startup or serverless. Say which you measured.
- **The compiler deleted your benchmark.** Use the result.
- **Order.** Running all the old and then all the new blames the code for a laptop heating up. Alternate them.
- **Debug builds, dev servers, an attached profiler.** Measure what ships.
- **The load generator ran out first.** Check its CPU.
- **The best run.** Report the median and the spread, with how many runs.
- **Local latency.** A query that takes 1 ms here takes 1 ms plus the network there, times however many queries there are.

## Finding it

Profile, then do the arithmetic: making something that's 5% of the time free gains you 5%. Look at waiting as well as CPU. Slow services are mostly waiting on queries in a loop, a lock, a pool or a neighbor.

- **Database:** count queries per request first. Then `EXPLAIN (ANALYZE, BUFFERS)` with real parameters, looking for estimated rows far from actual.
- **Browser:** field data over lab scores. LCP, INP and CLS at the 75th percentile, on a mid-range phone.
- **Memory:** compare two heap snapshots after the same action repeated. Growth that comes back down isn't a leak.

## After

Check that the output is identical, and measure the whole journey again. A function that's ten times faster inside a request that waits on the network changes nothing. Name what you paid: memory, staleness, complexity.

**Reply:** before and after with the median, spread, run count and conditions, what the profile showed, and "inconclusive" when it is.

Sources: [open and closed load](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/), [Google Benchmark](https://google.github.io/benchmark/user_guide.html), [Web Vitals](https://web.dev/articles/vitals).
