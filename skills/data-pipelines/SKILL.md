---
name: data-pipelines
description: Build or review pipelines that survive crashes, retries, late data and backfills without losing or duplicating records. Use for ingestion, queues, consumers, streaming, webhooks, scheduled jobs and reprocessing.
---

# Data pipelines

Assume the process dies between any two lines. The design is whatever makes the next run correct.

## Find the crash window

For each stage, write down what identifies an input, where the output goes, where progress is recorded, and which of those commit together.

| It dies | What must be true |
|---|---|
| Before the output commits | The input can be read again |
| After the output, before progress | Running again changes nothing |
| After progress, before the output | The record is lost. This order must be impossible |
| After an external call, before the reply | You can ask what happened, or retry with the same operation ID |

The usual fix is one transaction that claims a unique event ID and writes the result, and only then acknowledges the input. A "seen it" marker stored apart from the effect has its own crash window. A marker that expires before the oldest possible replay lets duplicates back in.

"Exactly once" in Kafka covers Kafka to Kafka. An email, a payment or another database needs its own key.

Take the event ID from the source. One you generate on arrival is new on every retry.

## Late and out-of-order data

- Keep event time and arrival time as separate columns.
- Say how late is too late, and where later records go. A watermark is an estimate, and something will arrive behind it.
- When a window emits twice, say whether the second result replaces the first or adds to it. Consumers will guess wrong.
- Updates need a version or a timestamp from the source, so an old one can't overwrite a new one. Deletes need a record too, or a replay brings the row back.

## Backfills

Run the same transformation code as live, into a separate place, up to a fixed source boundary. Keep its progress apart from live progress. Decide which side wins where they overlap. Compare keys and values before switching readers, and keep the old output until they've been checked.

## Bad records

One bad record shouldn't stop the rest or vanish. Send it to a quarantine with the reason and the original bytes, count it, and alert on the rate. In + quarantined + dropped must equal received.

## Prove it

Kill the process at each row of the table above and rerun it. Send the same batch twice. Send yesterday's record today. The final state must match a clean run.

Sources: [Kafka delivery semantics](https://kafka.apache.org/documentation/#semantics), [Beam windows](https://beam.apache.org/documentation/programming-guide/#windowing).
