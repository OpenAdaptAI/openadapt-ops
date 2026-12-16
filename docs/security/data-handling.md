---
description: >-
  Where each kind of data lives, how patient data and other identifiers are
  scrubbed, what a person reviews before anything leaves, and what the
  shareable receipt can hold.
---

# Data handling

OpenAdapt handles screens, typed values, and record identifiers from the
applications it drives. In a healthcare deployment these include protected
health information. This page says where each kind of data lives and what
can leave your network.

<figure class="oa-diagram-frame oa-map" aria-label="Where information goes">
<div class="oa-route">
<a class="oa-stage" href="../deployment-boundaries/" data-command="openadapt flow run bundle" data-input="App credentials and intended inputs" data-outcome="The target app receives typed values. Check where the app and verifier are hosted."><strong>Application</strong><small>Forms and records</small></a>
<a class="oa-stage" href="../../how-to/run/" data-command="openadapt flow run bundle" data-input="Approved inputs, workflow and verification settings" data-outcome="The runner controls the session, checks the result and writes evidence to disk."><strong>Local runner</strong><small>Actions · checks · evidence</small></a>
<a class="oa-stage" href="#encryption" data-command="openadapt flow at-rest status" data-input="Recordings, identifiers, reports and keys" data-outcome="Inspect encryption settings. Restrict plaintext drafts and exported HTML."><strong>Local storage</strong><small>Protected files</small></a>
</div>
<div class="oa-boundary">Optional transfers across the local boundary</div>
<div class="oa-choices">
<a class="oa-stage" href="#scrubbing" data-command="openadapt flow run bundle --allow-model-grounding" data-input="Screenshots or identity crops and configured destination" data-outcome="An external service can see image content. Review masking and allowed hosts first."><strong>Model service</strong><small>Optional → endpoint</small></a>
<a class="oa-stage" href="../subprocessors/#what-runs-send-to-openadapt" data-command="openadapt flow report-run" data-input="Run counts, outcome codes and digests" data-outcome="Reporting and connector callbacks can transmit metadata, including failure signals."><strong>Cloud reports</strong><small>Connector → workspace</small></a>
<a class="oa-stage" href="#review-recording-and-bundle-uploads" data-command="openadapt flow push" data-input="Exact sanitized bytes and recorded approval" data-outcome="Upload only after human review. Inspect redactions before signing off."><strong>Reviewed archive</strong><small>Reviewer → Cloud</small></a>
<a class="oa-stage" href="../../reference/receipts/" data-command="openadapt receipt publish" data-input="A reviewed public card with commitments" data-outcome="Publishing creates a link. Keep the full report and private openings on the runner."><strong>Public receipt</strong><small>Publisher → readers</small></a>
</div>
<figcaption class="oa-diagram-caption">The runner reads the app and writes local files. Model calls, Cloud reports, uploads and publication have separate destinations and controls.</figcaption>
</figure>

## Where each artifact lives

| Artifact | Holds identifiers? | Where it stays |
|---|---|---|
| Recording, bundle, `report.json` | Yes, on purpose: the right-record check and the audit trail need the literal identifiers | Inside your boundary. Encrypt with `OPENADAPT_BUNDLE_KEY` and an encrypted disk. |
| `REPORT.md` | May contain identifiers. Scrubbing depends on settings below | Inside your boundary. Review before sharing. |
| Sanitized copy | Reviewed and approved by a person | May go to OpenAdapt Cloud after approval |
| Public receipt card | Public fields, counts, digests, commitments and versions | Review before sharing |
| Halt report or remote decision task sent to Cloud | Fixed codes, counts and digests. Review workspace and workflow metadata separately | OpenAdapt Cloud |

Treat recordings, bundles, and run folders as protected data. Limit who can
read them, and keep them on an encrypted disk.

## Scrubbing

Install the local scrubber and its language model in the same Python
environment as OpenAdapt. To require masking in a shell session:

```bash
python -m pip install "openadapt[privacy]"
python -m spacy download en_core_web_sm
export OPENADAPT_FLOW_SCRUB=on
```

- `on` requires the scrubber and includes saved images. If the scrubber
  is unavailable, the run stops.
- `auto` uses the installed scrubber when available. Without it, text can
  be written in clear with a warning. Set `OPENADAPT_FLOW_SCRUB_IMAGES=1`
  for saved images.
- Test masking on synthetic data. Inspect what the agent can see and the
  files you intend to share. A wrapped command can contact its own model
  service. Keep raw values out of prompts, URLs and shell arguments.

The right-record check's evidence keeps literal identifiers, because
scrubbing them would make the check impossible. That evidence stays inside
your boundary.

## Review recording and bundle uploads

For recording or bundle uploads, send only a sanitized copy that a person approved.

1. `openadapt flow sanitize` writes a redacted copy and a list of every file
   and change. The original is never modified.
2. `openadapt flow review-sanitized` shows the original and the copy side by
   side in a viewer that listens only on this computer. The reviewer can add
   redactions; any change cancels an earlier approval.
3. `openadapt flow approve-sanitized` freezes the exact reviewed bytes as an
   archive and records who approved it.
4. `openadapt flow push` sends exactly those bytes. Cloud checks the
   manifest, the review state, and the archive's SHA-256 before accepting it.

Files the sanitizer can't handle, such as databases, video, audio, nested
archives, and symlinks, cause the sanitizer to refuse the whole copy.
Automatic masking can miss identifiers. Have a person inspect the redacted
copy before upload.

## What leaves the computer, by command

Check the application, agent, model and verifier destinations before a run.
A fully offline installation needs all of them inside your network.

| Command | Where it connects | Data transfer |
|---|---|---|
| `record`, `replay`, `run`, `resume` | The record check's endpoint, and the API in `actuation:` when one is set | The record check's query, and the values an API save writes |
| The same, with model grounding on | The model endpoint | Screenshots. Under patient-data mode, only to hosts on `phi_grounding_allowlist`. |
| The same, with `OPENADAPT_FLOW_VLM_URL` set | A model server on your network | Crops and screenshots. Identity crops sent to it aren't scrubbed. |
| The first browser run on a computer with no Chrome or Edge, or with `OPENADAPT_FLOW_BROWSER=bundled` | Playwright's download server, once | A request for Chromium; nothing from the workflow. `OPENADAPT_FLOW_NO_AUTO_INSTALL=1` skips the download. |
| `run --report`, `report-run`, `report-break`, `connector` | OpenAdapt Cloud | Counts, digests, and fixed codes. See [Subprocessors](subprocessors.md#what-runs-send-to-openadapt). |
| `run --cloud-execution-id`, `attach-seal` | OpenAdapt Cloud | Flow sends an authenticated GET request with the execution ID, then stores the returned receipt in the local run report. |
| `openadapt wrap --upload` | `/api/v1/receipts` on OpenAdapt Cloud or the host set by `OPENADAPT_SEAL_ENDPOINT` | With `OPENADAPT_CLOUD_KEY` or `OPENADAPT_API_KEY` set, the wrapper posts the full local effect report if one exists. Cloud rejects the Flow 4.2.0 format. The bytes still leave the computer. |
| `connect`, `login` | OpenAdapt Cloud | A pairing code or an ingest token |
| `push` | OpenAdapt Cloud | The approved sanitized bytes only |
| `openadapt receipt keys pin` | `app.openadapt.ai/api/public/seal-keys`, or `--url` | Nothing; it downloads the public keys. `openadapt verify` fetches a URL. Local files and folders can be checked offline. |
| `console --remote-decisions`, with `human_decisions.remote.enabled` | OpenAdapt Cloud | A signed task: IDs, digests, fixed codes, counts, and expiry. No screenshot or free text. See [Answer a halt from a phone](../how-to/answer-from-a-phone.md). |
| The desktop decision portal, when your organization publishes it with `customer_ingress` | A paired phone, through your own HTTPS ingress | Screen crops and halt detail. Nothing goes to OpenAdapt Cloud. |
| `countersign add`, `countersign timestamp-baseline` | Sigstore's public timestamp service by default, or the service named by `--tsa-url` | A 32-byte digest and a random nonce; no record content, names, or identifiers. `--no-timestamp` on `add` sends nothing. |
| `openadapt agent authoring connect` | `openadapt.ai`, outgoing HTTPS only | The link it claims, then it polls for authoring requests |

Commands are `openadapt flow` commands unless the table names another one.

The default timestamp service is
`https://timestamp.sigstore.dev/api/v1/timestamp`. `--tsa-cert PEM` pins
the certificate of another service. No other `countersign` command connects
to the network; see
[Receipts](../reference/receipts.md#the-timestamp-service).

## Encryption

- **At rest** Flow normally encrypts recordings, bundles and run folders. A wrapper's
  draft can contain a plaintext recording and bundle during compilation.
  Use `openadapt flow at-rest status` to inspect the keys and policy.
  Back up the keys separately from the artifacts. Keep unencrypted exports
  such as the quickstart's offline HTML page private. Regulated runs require
  an encrypted bundle. See [configuration](../reference/configuration.md).
- **In transit:** Cloud APIs use HTTPS. Flow refuses plain `http://` to the
  Windows agent server on any host other than `localhost`, because
  screenshots can show patient data.
