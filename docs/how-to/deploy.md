---
description: >-
  Choose where workflows run: on a computer you control, fully offline, with
  an optional on-site model server, or connected to OpenAdapt Cloud.
---

# Deploy

Choose a runner that can reach the app and meets your data handling rules.

| Runner | When to use it |
|---|---|
| Local workstation or private network | Keep recordings and sensitive fields under your control. |
| Managed Cloud browser | Run non-regulated web tasks without protected health information. |
| Connected runner | Use Cloud for scheduling or review while the runner stays on your network. |
| Remote browser sandbox | Your agent already runs in a separate test environment. |

Model grounding is off unless you set `runtime.allow_model_grounding: true`
or pass `--allow-model-grounding`. The application, agent and any configured
services can still use the network.

## On-premises, offline

The offline package is in
[`packages/flow/deploy/on-prem`](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/packages/flow/deploy/on-prem).
It installs a versioned release from a local folder of wheels, sets up a
storage layout, a file-based job queue, a hash-chained audit log, and
systemd units:

```bash
cp onprem.example.yaml onprem.yaml      # set storage_root and the rest
sudo ./install.sh --config onprem.yaml --wheelhouse ./wheels --systemd
sudo systemctl enable --now openadapt-flow-runner.path
```

To run a job, drop a descriptor in the inbox. It names the bundle and its
inputs and holds no patient data:

```bash
cat > /srv/openadapt/jobs/inbox/triage-0001.job <<'EOF'
bundle=/srv/openadapt/bundles/vitals-triage
params=patient_ref=PT-INTERNAL-42;note=Reviewed
EOF
```

The runner runs it, adds a record to `audit/audit.log`, and files the job
under `jobs/done` or `jobs/failed`. To check that nothing can leave:

```bash
OPENADAPT_FLOW_SCRUB=on ./bin/verify-airgap.sh --config onprem.yaml --probe --audit
```

`verify-airgap.sh` scans the configuration for any address outside your
network or any cloud key. With `--probe` it checks that a public address
can't be reached, and with `--audit` it checks the audit log's hash chain.
The firewall is the real control; this script checks the software side.
`install.sh --update` and `install.sh --rollback` replace a release
atomically. Put `storage_root` on an encrypted disk; OpenAdapt doesn't manage
the disk key.

A Docker Compose file is included as an alternative to systemd. It puts the
runner on a network with no route to the internet.

## Add a model server on your network

A single GPU server can serve several runners that have no GPU. It answers
three questions: whether two crops show the same record (it can only say no,
never yes), where a described target is, and whether an expected state holds.
Its answer about a target is only a proposal: the deterministic right-record
check still decides before any click. If the server is down, the run stops.

The server is the `openadapt-flow-vlm-service` command, installed with the
`service` extra of `openadapt-flow`. On each runner, set
`OPENADAPT_FLOW_VLM_URL` to the server's address and turn on model grounding
in the deployment file. Details are in
[On-prem VLM inference service](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/docs/deployment/ON_PREM_VLM.md).

## OpenAdapt Cloud

OpenAdapt Cloud at `app.openadapt.ai` is an optional workspace for teams. It
runs browser workflows on a managed runner. Desktop, RDP, and Citrix
workflows still run on your own computers; Cloud delivers tasks to them and
collects their reports. Each Cloud action belongs to exactly one active
**organization**, and so does every token and workflow. Sign-in and
two-factor settings are in [Account security](../security/account-security.md).

Connect a computer with a five-minute, one-use pairing code from Cloud
settings:

```bash
openadapt connect --pairing <code>
```

The credential is saved in the operating system keychain. The command can't
run terminal commands or give the browser access to the shell.

To send a recording or bundle to Cloud, sanitize it first. Sanitizing writes
a redacted copy and never changes the original. A person reviews the copy
locally and approves it, and `push` sends exactly the approved bytes:

```bash
openadapt flow sanitize rec --kind recording --out rec.sanitized
openadapt flow review-sanitized rec.sanitized --original rec
openadapt flow approve-sanitized rec.sanitized --original rec --reviewer you@example.com
openadapt flow push rec.sanitized --kind recording
```

A bundle also needs `validate-hosted`, which binds the exact recording,
bundle, policy, run report, and target to a one-time Cloud challenge before
`push --kind bundle` accepts it. The `--report` option sends a summary. A connected runner
can also send job callbacks and [failure signals](../security/subprocessors.md#what-runs-send-to-openadapt).
Only staged actions go to the [Prepare queue](../cloud/prepare-queue.md).

[Cloud](../cloud/index.md) adds shared sign-off, receipt review and
audit retention. Review [commercial terms](../security/engagements.md#run-openadapt-yourself)
and the [deployment boundary](../security/deployment-boundaries.md)
before connecting a runner.

## Bring your own sandbox

For a remote browser, provide the connection through `OPENADAPT_CDP_URL`.
Check the local replay report and reopen the record in the app. Flow
4.2.0's [effect report](wrap.md#4-change-one-input-and-check-the-report)
is incompatible with Cloud's receipt endpoint.
See [cloud sandboxes and private VPCs](verify-cloud-sandboxes.md).
