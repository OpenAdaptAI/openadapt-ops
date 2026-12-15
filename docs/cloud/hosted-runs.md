---
description: >-
  How OpenAdapt Cloud schedules runs on its managed runner: one hosted run in
  progress per organization, the rest in a first-in, first-out queue.
---

# How hosted runs queue

The managed browser runner handles non-regulated web workflows without
protected health information. A standard hosted slot runs one job at a
time. Check your [plan](https://openadapt.ai/pricing) for concurrency limits.

## What counts toward your plan

A hosted run counts toward your allowance when it reaches a recorded result, including a stop for review. Failed runs and requests refused before execution do not count.

[Compare local, hosted and managed plans](../security/engagements.md#run-openadapt-yourself).

## What happens when you start a run

| The run | While another hosted run is in progress |
|---|---|
| Started from the dashboard or `POST /api/runs` with no inputs | Waits in the queue. The response is `202` with `hosted_queue.position` |
| A scheduled run | Waits in the queue |
| Started with typed inputs, or an Execute request | Refused with `409` and code `hosted_run_in_progress`. Retry when the current run finishes |
| A run on your own computer (a connected runner) | Not affected; it doesn't use a hosted slot |

Runs with inputs can't wait because Cloud doesn't store a run's inputs.

## Order

Waiting runs start in the order they were queued. When a hosted run finishes,
Cloud starts the oldest waiting run. Cloud also checks the queue every
scheduler tick, so a run whose slot was freed by a lost or timed-out run
still starts.

Each run goes to the managed runner at most once. A workflow can have only
one active run, so a second run of the same workflow is refused immediately.
