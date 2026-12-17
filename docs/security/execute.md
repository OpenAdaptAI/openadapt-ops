---
description: >-
  OpenAdapt Execute, the API that lets a software provider run an authorized
  transaction in an application it can't integrate with, and get a signed
  receipt back.
---

# Execute

Execute lets a software or service provider complete an authorized
transaction in an application it can't integrate with directly. The
provider's product decides what to do. OpenAdapt runs the qualified workflow
on a runner in the customer's environment and returns a receipt. Cloud
signs it when a signing key is configured.

!!! note "Private pilot"
    Execute is available to approved pilot partners. This page describes the
    contract. It doesn't publish credentials, an SDK, or a webhook address.
    The request and receipt schemas are published in the engine
    (`openadapt_flow.contracts.execute`).

## How a request works

Execute is asynchronous. A transaction can wait for a person, wait for a
reconciliation, or resume after a runner restarts, so the caller gets an
execution ID and watches its state.

An `ExecuteRequestV1` has these fields:

| Field | What it is |
|---|---|
| `schema_version` | `openadapt.execute-request/v1` |
| `qualification_id` | The qualification the workflow passed |
| `workflow_version`, `workflow_digest` | The exact workflow |
| `environment_id` | The customer environment and runner |
| `parameters` | Typed inputs |
| `idempotency_key` | The same key with the same request returns the existing execution; a different request under the same key is refused |
| `authorization_context` | `actor_id` and `authorization_reference` |
| `effect_strength_schema_version`, `minimum_effect_strength` | The weakest record check the caller accepts |

The runner checks the authorization against the exact bundle and inputs
before it acts. The service can't substitute a different bundle, loosen the
policy, or reuse an authorization for other inputs.

## States and outcomes

| State | Meaning |
|---|---|
| `queued` | Accepted for dispatch |
| `running` | The runner is working |
| `decision_required` | A question is waiting for an authorized person |
| `waiting_for_reconciliation` | A save may or may not have happened; someone must check the record before anything continues |
| `terminal` | Finished, with one outcome and a receipt |

| Outcome | Meaning |
|---|---|
| `verified` | Authorization, identity, and record checks all passed |
| `halted_before_effect` | Stopped, with evidence that nothing was saved |
| `reconciliation_required` | Whether the save happened is uncertain or conflicting. Don't send the write again; check the record first. |
| `failed_platform` | A platform failure before anything could be saved |
| `rejected_policy` | Refused before any save by qualification, authorization, identity, environment, or policy |
| `rolled_back_verified` | A configured undo ran and was confirmed. This confirms only the undo. |

To confirm a save, require a trusted signer and `outcome: verified` for
the intended execution. Demo keys and synthetic targets are examples only.

<span id="the-seal"></span>

## The countersigned receipt

Cloud can sign any terminal Execute outcome, including failures, refusals
and uncertain saves. A valid signature tells you who issued the receipt
and whether it changed. Execute requires an independent read (Cloud tier 2)
or evidence from the other party (tier 3) to confirm a save.
`rolled_back_verified` confirms only the undo.

The `ExecuteEvidenceReceiptV1` identifies the execution, workflow version
and digest, qualification, environment and runner. It records the outcome,
how the result was checked, any delivery uncertainty and the evidence digest.

A locally verified Flow run can return `done` with `"proof": "local"`
without a Cloud signature. To fetch the matching Cloud receipt for a
locally `VERIFIED` run, use [`--cloud-execution-id` or `attach-seal`](../reference/receipts.md#attach-a-cloud-receipt-to-a-local-run).

Anyone with the receipt can check it online or offline. See
[Check a receipt online](../cloud/verify-a-receipt.md). To be told when an execution
stops before any save, subscribe an endpoint to `execution.halted`; see
[Get alerts when a run stops](../cloud/stop-alerts.md#the-executionhalted-webhook).

`openadapt flow encrypt` is a different command: it encrypts a bundle for
deployment and doesn't write a receipt. `openadapt flow seal` is its older
name.

## Try the contract locally

`openadapt flow serve-execute` starts a local reference server on
`127.0.0.1:8787` with a generated bearer token. `--seed-mockmed` adds
synthetic MockMed admissions for testing. It is for development and
isn't the hosted service.

## Attended and unattended

Attended means a person is in session and answers when the run stops to ask.
Unattended needs a dedicated agent identity, privileged access management,
and session recording, and it is qualified separately.

To start, see [Engagements](engagements.md).
