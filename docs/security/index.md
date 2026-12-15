---
description: >-
  Review the deployment, access controls, data handling and agreements
  for your workflow.
---

# Security and procurement

Review the runner, the data it can see and who can approve each action.
Ask for the signed agreement or report if you need evidence for a formal
review. [Compare plans and test fees](engagements.md) or
[book a workflow test](https://openadapt.ai/book#test).

## Where the runner works

For a checked workflow, configure the runner to check the
record identifier and any required approval before submitting. Afterward
check that the form closed, no error appeared and the saved values
match. The runner can reopen the record in a separate read-only session. The
[report](../reference/artifacts.md) records the method and outcome.

Install and [require masking](data-handling.md#scrubbing) for private fields.
In `auto` mode text can remain in clear and saved images need separate
configuration. Local Flow `run` defaults to `each_item`, Cloud dispatch uses
`not_gated` and [Prepare](../cloud/prepare-queue.md) holds only staged actions.
`replay` can save without checking. A [signature](../reference/receipts.md)
authenticates the report even when the save remains uncertain.

The local harness and receipt verifier are MIT licensed.
[Cloud](../cloud/index.md), Portal Packs and enterprise controls are
commercial. An agreement covering protected health information requires
a separate review.

## Core controls

| Control | What it does |
|---|---|
| Local execution | Run inside a network you control. Review agent, app and model connections separately. `verify-airgap.sh` checks the software side and probes that a public address can't be reached. |
| Right-record check | Before a protected save, the screen must show the record the inputs name. |
| Record check | After a consequential change, a graded check confirms the target state and stamps `checked_how`. `refuted` and `indeterminate` both stop the run. |
| Production requirements | Under Standard and Regulated, `run` refuses to start without certification, identity coverage, record checks, and a production admission. Regulated also refuses unencrypted bundles. |
| Encryption at rest | Flow encrypts local artifacts by default. Back up the device key. See [data handling](data-handling.md#encryption). |
| Single-use authorization | Each governed run's authorization is bound to the bundle digest, input digest, policy, and record-check digests. |
| Secrets | Runtime secret inputs come from the environment or OS keychain. Protect recordings and run artifacts inside the deployment boundary. See [Data handling](data-handling.md). |
| Model calls | Flow model grounding is off by default. An external agent can call its own provider. Enabling grounding is an explicit setting, and patient-data mode limits model endpoints to an allowlist. |
| Changes to a program | A repaired program passes review, replay and fault campaigns, approval by a person, and a canary before it replaces the active one. |

## Security assurance

Readiness work, agreement preparation, and application testing each have a
scope and evidence record. The current phases are:

| Area | Current phase |
|---|---|
| SOC 2 | **Type I readiness underway**, covering the Security and Confidentiality criteria. As of 2026-11-20, the system description, control mapping and security policies are drafted, and a dated readback of our source-control and CI settings is recorded. We don't hold a SOC 2 report yet. |
| HIPAA BAA | **Readiness underway; deployment review packet prepared.** Workflows with patient data run inside a boundary you control. Data-flow questions, agreement review notes and a safeguards checklist are ready for each engagement's review. A BAA is decided per engagement. |
| Security testing | **Internal testing underway.** The first round of testing of the hosted service, on a staging copy, ran on 2026-11-20. An independent penetration test is planned. |
| Vulnerability disclosure | Private reporting is available. See [Vulnerability disclosure](vulnerability-disclosure.md). |
| Subprocessors | Hosted services only. See [Subprocessors](subprocessors.md). |
| Supply chain | GitHub Actions pinned by commit SHA, Dependabot, and checksums plus a software bill of materials on Desktop releases. See [Release integrity](release-integrity.md). |

For the current security packet or a scoped deployment review, email
[hello@openadapt.ai](mailto:hello@openadapt.ai).

## Pages in this section

- [Data handling](data-handling.md): where each kind of data lives, how
  patient data is scrubbed, and what may leave your network.
- [Deployment boundaries](deployment-boundaries.md): the three places a
  workflow can run and what crosses each boundary.
- [Evidence](evidence.md): what has been tested, on which surface, and how.
- [Subprocessors](subprocessors.md): hosted providers, what runs send to
  OpenAdapt, and retention.
- [Release integrity](release-integrity.md): which releases are admitted for
  production, and how to check a download.
- [Independent acceptance tests](engagements.md): how candidates compare with staff,
  what you provide, and what you get.
- [Execute](execute.md): the API for software providers.
- [Procurement FAQ](procurement-faq.md).
- [Vulnerability disclosure](vulnerability-disclosure.md).

The engine's own list of limits is in
[Limits](../explanation/limits.md).
