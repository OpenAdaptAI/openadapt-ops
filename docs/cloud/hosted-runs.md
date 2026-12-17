---
description: >-
  How many hosted runs can start at once on each plan, which requests wait
  in order and which return 409.
---

# How hosted runs queue

The managed browser runner handles non-regulated web workflows without
protected health information. Your plan sets the number of hosted runs
that can run at once.

| Plan | Concurrent hosted runs |
|---|---|
| Free | 1 |
| Pay as you go (PAYG) | 2 |
| Builder | 3 |
| Dedicated Runner | 1 per runner |

## What counts toward your plan

A hosted run counts toward your allowance when it reaches a recorded result, including a stop for review. Failed runs and requests refused before execution do not count.

Free stops at 100 hosted runs per month. With an active PAYG subscription,
each run after the first 100 costs $0.05. Builder includes 2,000 monthly
runs and charges $0.04 for each additional run.

[Compare local, hosted and managed plans](../security/engagements.md#run-openadapt-yourself).

## What happens when you start a run

| The run | When all hosted slots are busy |
|---|---|
| Started from the dashboard or `POST /api/runs` with no inputs | Waits in the queue. The response is `202` with `hosted_queue.position` |
| A scheduled run | Waits in the queue |
| Started with typed inputs, or an Execute request | Refused with `409` and code `hosted_run_in_progress`. Retry when a slot opens |
| A run on your own computer (a connected runner) | Not affected; it doesn't use a hosted slot |

Runs with inputs can't wait because Cloud doesn't store a run's inputs.

## Order

Waiting runs start in the order they were queued. When a hosted run finishes,
Cloud starts the oldest waiting run. Cloud also checks the queue every
scheduler tick, so a run whose slot was freed by a lost or timed-out run
still starts.

Each run goes to the managed runner at most once. A workflow can have only
one active run, so a second run of the same workflow is refused immediately.
