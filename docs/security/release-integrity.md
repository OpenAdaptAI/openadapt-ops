---
description: >-
  Which OpenAdapt releases are admitted for production use, how the public
  record works, and how to check a download.
---

# Release integrity

## Which releases are admitted for production

All seven components must pass before OpenAdapt is approved for production.
Each row covers one exact release. Check that the version you downloaded
matches the approved version. The evidence may predate the CLI in these guides.

The public record lists a 30-day maximum for **dated admissions**.
The newer `until_revoked` format has `expires_at: null`. It has no
calendar expiry. Its supporting evidence, keys, revocation status and
published release must still pass current checks. An expired or revoked
latest admission never falls back to an older one.

<span id="read-the-status"></span>

## Check the seven Production targets

The browser checks the published record against live authorities on this
visit. Dates are UTC. The issue date and any recorded verification date
describe historical evidence. Only a successful live check shows a
Production label and links to its acceptance evidence. No earlier
browser success is cached.

- **Missing** means the record or its verification is absent. **Stale**
  means the evidence and current ledger disagree. Request matching evidence.
- **Network unavailable** can mean a timeout, blocked request or rate limit.
  Retry later. With JavaScript disabled no check runs.
- **Incompatible release** means PyPI has a different version. An
  integrity or trust failure requires investigation before deployment.
- For Cloud and Docs a package comparison cannot prove what is deployed.
  Ask for a current deployment observation tied to the release ID.

| Production target | Production status | What it is |
|---|---|---|
| [OpenAdapt](https://github.com/OpenAdaptAI/OpenAdapt) | <span data-openadapt-production-target="openadapt" aria-live="polite">Not checked. This page needs JavaScript and network access.</span> | The `openadapt` command and installer |
| [OpenAdapt Flow](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/packages/flow) | <span data-openadapt-production-target="flow" aria-live="polite">Not checked. This page needs JavaScript and network access.</span> | The compiler and runtime |
| [OpenAdapt Agent](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/packages/agent) | <span data-openadapt-production-target="agent" aria-live="polite">Not checked. This page needs JavaScript and network access.</span> | The MCP server and Agent Skills |
| OpenAdapt Capture | <span data-openadapt-production-target="capture" aria-live="polite">Not checked. This page needs JavaScript and network access.</span> | The desktop recorder |
| [OpenAdapt Desktop](https://openadapt.ai/download) | <span data-openadapt-production-target="desktop" aria-live="polite">Not checked. This page needs JavaScript and network access.</span> | The desktop app |
| [OpenAdapt Cloud](https://app.openadapt.ai/) | <span data-openadapt-production-target="cloud" aria-live="polite">Not checked. This page needs JavaScript and network access.</span> | The hosted workspace |
| OpenAdapt documentation | <span data-openadapt-production-target="docs" aria-live="polite">Not checked. This page needs JavaScript and network access.</span> | This site |

The record itself is
[production-lifecycle.json](https://docs.openadapt.ai/production-lifecycle.json),
with its verification results in
[production-lifecycle-verifications.json](https://docs.openadapt.ai/production-lifecycle-verifications.json).
From the command line:

```bash
openadapt flow admit status
```

`admit status` reads the public record and prints which Flow releases are
admitted. It never signs anything. Add `--check` to exit 1 unless Flow holds a
live admission.

## What a release admission requires

Each component's admission needs evidence that names the task, environment,
condition, record check, and failure categories, with at least three trials
per task per condition. It must report the silent-incorrect-success and
over-halt counts, including zeros, and include at least three trials where
delivery is deliberately made uncertain. Each of those must end
`RECONCILIATION_REQUIRED` without a blind retry. Model calls on healthy runs,
silent wrong successes, wrong-record saves, and duplicate saves must all be
zero. Evidence for one component can't admit another.

## Workflow admissions

A release admission says a component passed. It doesn't qualify your
workflow. A production run also needs an active signed admission for the
exact bundle. The run refuses a missing, expired, revoked or mismatched
admission. Changing the bundle or anything it is bound to, such as
the input schema, needs a new qualification. See
[Certify and qualify a workflow](../how-to/certify-and-qualify.md#admission).

The public list of workflow admissions is
[production-workflow-admissions.json](https://docs.openadapt.ai/production-workflow-admissions.json).
Every entry today is `remote-safe-synthetic`: tutorial bundles with
`bundle_version` `0.0.0-synthetic` and one reference bundle. A retained row
doesn't establish current qualification. Check the exact workflow, runtime,
and current authority before a run. Synthetic evidence does not qualify a
customer workflow.

## Check a download

**Python packages** install from PyPI. Pin the exact versions a workflow was
qualified on.

**OpenAdapt Desktop** [0.35.6](https://github.com/OpenAdaptAI/OpenAdapt/releases/tag/openadapt-desktop-v0.35.6)
includes `SHA256SUMS`, per-platform metadata and a CycloneDX software
bill of materials. The Apple silicon and Intel disk images have ad hoc
signatures and lack Apple notarization. Windows installers lack a publisher
signature. Linux installers have GitHub attestations.

Download the installer and `SHA256SUMS` from the same release. In the
download folder, replace the example filename with the exact name of your
installer. Compare the entire SHA-256 value with the matching line in
`SHA256SUMS`. If it differs or the filename is missing, stop.

=== "macOS"

    ```bash
    shasum -a 256 installer.dmg
    ```

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\installer.msi -Algorithm SHA256
    ```

=== "Linux"

    ```bash
    sha256sum installer.deb
    ```

A matching digest checks the download against the release file. Follow
your organization's software signing policy before installing.

## Source and build controls

- The engine, agent, and launcher are MIT-licensed and public in
  [OpenAdapt](https://github.com/OpenAdaptAI/OpenAdapt).
- GitHub Actions are pinned by commit SHA, and dependencies are updated
  through Dependabot.
- Report a pinning gap or other supply-chain finding as described in
  [Vulnerability disclosure](vulnerability-disclosure.md).
