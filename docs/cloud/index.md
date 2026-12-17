---
description: >-
  What OpenAdapt Cloud adds to a workspace: stop alerts, an online receipt check,
  repair review, and the hosted run queue.
---

# OpenAdapt Cloud

[OpenAdapt Cloud](https://app.openadapt.ai) is the optional commercial
workspace for team approvals, policies and audit retention.
[Connect a runner](../how-to/deploy.md#openadapt-cloud) to send work
to a machine you control. Only actions staged for Prepare wait for team review.

A hosted run counts toward your allowance when it reaches a recorded result, including a stop for review. Failed runs and requests refused before execution do not count.

- [Prepare sign-off queue](prepare-queue.md) lets reviewers approve or reject a held submission and check the result.
- [Get alerts when a run stops](stop-alerts.md): email, a phone notification,
  and the `execution.halted` webhook.
- [Check a receipt online](verify-a-receipt.md): the public verification
  page and its API.
- [Review a repair](review-a-repair.md): approve or reject a proposed fix
  before the runner tests it.
- [How hosted runs queue](hosted-runs.md) explains each plan's limits.
  When all slots are busy, eligible runs wait in order. Requests with
  inputs and Execute requests receive `409`.

To answer a stopped run from a phone, see
[Answer a halt from a phone](../how-to/answer-from-a-phone.md).
