---
description: >-
  Choose a command for agent tasks, local replay, approvals, verification or deployment.
---

# Command reference

Run `uvx --python 3.12 openadapt@latest quickstart` for the local sample.
Install with `python -m pip install openadapt==1.28.0 openadapt-flow==4.2.0` to use the commands
below. Check installed versions with `openadapt version`.

These examples cover OpenAdapt 1.28.0 and Flow 4.2.0. See
[launcher and agent help](cli-help.md) and [all Flow commands](flow-commands.md)
for the options generated from the released packages.

## Wrap an agent

| Command | Purpose |
|---|---|
| `openadapt wrap --task task.json -- COMMAND` | Let an agent use the local MCP endpoint. Add `--person "Your Name"` before `--` for attended admission. |
| `openadapt wrap run --task task.json` | Repeat a workflow that passed its checks with the inputs it accepts. Add `--param NAME=VALUE` for each input. |

Use the [released JSON starter](../how-to/wrap.md) with a record verifier and
test inputs. The [Run 0 preview](../how-to/run-0-preview.md) needs a separate
source installation.

Configure [masking](../security/data-handling.md#scrubbing) before handling
private data. Local Flow `run` defaults to `each_item` approval. Cloud dispatch
uses `not_gated` and only staged actions enter [Prepare](../cloud/prepare-queue.md).
Approval permits a submission. Read the result to learn whether the declared
checks confirmed it.

## Launcher commands

| Command | What it does |
|---|---|
| `openadapt quickstart [--watch] [--open] [--out DIR]` | Run the [sample](../tutorials/quickstart.md), check the saved note and resume a batch after restart. Use `--watch` to show the browser or `--open` to open the receipt. |
| `openadapt setup [--client CLIENT] [--dry-run] [--undo]` | Adds the OpenAdapt MCP server and skill to Claude Code, Cursor, Codex, and Gemini CLI, for each one installed. Prints every change; `--undo` reverses them. |
| `openadapt verify serve` | Serves write verification to any MCP client: submit declared writes for checking and inspect the result. Python agents use `openadapt.verify` instead. `openadapt verify ledger` lists, reconciles, and releases writes whose outcome isn't known yet. |
| `openadapt shadow` | Checks each write an agent makes against the configured record source, without blocking it. Same as `openadapt flow shadow`. |
| `openadapt record`, `openadapt compile`, `openadapt run` | Same as `openadapt flow record`, `compile`, and `run`, with the same options. |
| `openadapt pull NAME [--list]` | Downloads a packaged workflow. Same as `openadapt flow pull`. |
| `openadapt bench medplum` | A public benchmark you can rerun: your agent writes to a local Medplum and OpenAdapt checks every write. |
| `openadapt doctor [--backend SURFACE]` | Checks this computer's requirements, for one surface if given. |
| `openadapt deploy [--backend SURFACE] [--secret-ref REF]` | Checks this host and prints the deployment path for a surface. Takes secret references only (`env:NAME` or `keychain:service/item`). |
| `openadapt connect --pairing CODE` | Pairs this computer with an OpenAdapt Cloud workspace. |
| `openadapt verify TARGET` | Checks a local file or run folder offline. A receipt URL requires a network fetch. Prints who signed it and refuses any unknown signer. Same as `openadapt receipt verify`. |
| `openadapt receipt view\|publish\|unpublish\|claim` | Shows a receipt as an offline page, publishes or takes down its public version, and adds published receipts to your Cloud workspace. `openadapt receipt keys pin` and `show` manage the trusted keys. The `openadapt seal` commands still work. See [Receipts](receipts.md). |
| `openadapt version` | Prints installed package versions. |

## Verbs at a glance

`openadapt flow VERB` and `openadapt-flow VERB` are the same command.

| Verb | What it does |
|---|---|
| [`demo`](#try-it) | Compares a verified run with a stopped run on sample data. |
| [`tutorial`](#try-it) | The engine side of `openadapt quickstart`. |
| [`demo-record`](#try-it) | Serves the MockMed test app and records the standard triage demonstration. |
| [`record`](#record) | Records a demonstration in a browser, on the desktop, or in an RDP or Citrix client window. |
| [`confirm-surfaces`](#record) | Confirms the windows a cross-window recording used, so the recording can compile. |
| [`browser-accessibility`](#record) | On Linux, starts Chrome, Chromium, Edge, and Brave so `record` can read clicks in them. Writes only your own launcher entries. |
| [`narration`](#record) | Transcribes a recording's spoken narration on this computer, scrubs it, and lines it up with the steps. |
| [`compile`](#build) | Compiles one recording into a bundle. |
| [`induce`](#build) | Learns one program from two or more recordings, or refuses and lists the recordings it needs. |
| [`for-each`](#build) | Wraps a bundle in a loop over a worklist. |
| [`compose`](#build) | Chains bundles from different surfaces, passing confirmed values. |
| [`process`](#build) | Builds a process from separately admitted parts, each with its own admission. |
| [`disambiguate`](#build) | Asks the open questions in an induced program as multiple choice. |
| [`intake`](#build) | Fills a workflow's inputs from a referral PDF, fax image, or email. |
| [`api`](#build) | Shows or admits API steps compiled from a recording's network capture. None runs until a person admits it. |
| [`learn`](#build) | Learns the app's own per-request writes from checked traffic and, after approval, adds them to the contracts. |
| [`variants`](#build) | Builds a variant set: separately admitted variants of one workflow, chosen before the run starts. |
| [`route`](#build) | Shows which admitted variant a variant set would run for one item. Runs nothing. |
| [`sections`](#build) | Shows, renames, merges, or splits a compiled program's named sections. |
| [`visualize`](#inspect) | Draws a bundle as HTML, Mermaid, or JSON. |
| [`lint`](#check) | Lists what the program doesn't cover yet. |
| [`scaffold-verifier`](#check) | Drafts record checks from a recording or bundle, for a person to complete. |
| [`check`](#check) | Records how a person would check a save, then admits that check for a bundle. |
| [`bind-record-checks`](#check) | Attaches reviewed record checks to a compiled bundle, in a new bundle. |
| [`certify`](#check) | Checks a bundle against a policy. |
| [`qualify`](#check) | Manages and runs a bundle's qualification against normal and fault cases. |
| [`propose-qualification`](#check) | Same as `qualify propose`. |
| [`verify-run`](#check) | Reads the configured record source and rules on a save that an agent, a script, or a person reported. |
| [`known-ids`](#check) | Admits a system-of-record export as the known-ID list that identity checks use. |
| [`reconcile`](#check) | Checks that the systems in a prior authorization or claim agree, and reports each mismatch. |
| [`shadow`](#check) | Checks each write an agent makes against the configured record source, without blocking it, and writes a report. |
| [`countersign`](#check) | Timestamps, countersigns, and discloses fields of a receipt, and exports a dossier. |
| [`receipt`](#check) | Checks a signed write receipt offline, or exports the keys that check it. |
| [`redact-report`](#check) | Removes session tokens and credentials from a run's `report.json` so it can be signed again. Keeps the original locally. |
| [`local-seal`](#check) | Signs receipts with this computer's key, offline. |
| [`seal`](#check) | Writes an encrypted copy of a bundle using `OPENADAPT_BUNDLE_KEY`. `encrypt` is its new name; `seal` still works. |
| [`admit`](#check) | Reads the public release-admission list. It never signs anything. |
| [`replay`](#run) | Performs every step of a bundle against a real app. Never checks the record. |
| [`run`](#run) | Runs a bundle with the checks required by its profile. |
| [`resume`](#run) | Continues a paused durable run from its last confirmed step. |
| [`approve`](#run) | Records a decision that lets a paused run resume. |
| [`item-approval`](#run) | Lists, approves, or declines the saves a run is waiting on. |
| [`deferred`](#run) | Settles saves that a later report confirms, such as claim acknowledgments or exports. |
| [`approver-grant`](#run) | Signs or checks a grant that lets named agents or systems answer saves. |
| [`explain`](#inspect) | Explains a finished run in plain words, with the next command. |
| [`triage`](#run) | Orders verified saves for review and proposes one batch approval. |
| [`attach-seal`](#run) | Fetches Cloud's Execute receipt and stores it in a locally `VERIFIED` run's report. |
| [`bench`](#inspect) | Replays a bundle many times against MockMed and summarizes. |
| [`benchmark`](#inspect) | Compares compiled replay with a computer-use agent on MockMed. The agent side needs an Anthropic API key and costs money. |
| [`silent-saves`](#inspect) | Runs a fault-injection test from a source checkout. |
| [`teach`](#repair) | Turns a fix demonstration for a halted run into a guarded branch. |
| [`teach-branch`](#repair) | Learns a guarded branch from two or more halts fixed the same way. |
| [`teach-authorization`](#repair) | Creates, signs, or checks what a teaching agent may do, signed by a person's approver key. |
| [`repair`](#repair) | Moves a repaired bundle through review, campaigns, approval, staging, canary, and rollback. |
| [`undo`](#repair) | Declares, approves, and runs undo steps for a stopped run, with verification. |
| [`rollback`](#repair) | Qualifies a compensating rollback on a test copy, with a stop before and after every save. |
| [`cleanup`](#repair) | Qualifies the cleanup that leaves a clean screen after a halted item. |
| [`fleet`](#repair) | Sets fleet drift patches, opt-in per app family. |
| [`jit`](#agents) | Reviews, admits, or rejects a draft bundle compiled from a computer-use agent's run. |
| [`compile-agent`](#agents) | Runs a computer-use agent once against `--url`, checks the record it wrote, and compiles the run into a program. It writes to that app, so use a test copy. |
| [`guard`](#agents) | Attaches to an agent's Chromium over CDP, holds each save until the right record is on screen, reads it back, and records the run. |
| [`emit-skill`](#agents) | Writes an Agent Skill for a bundle. |
| [`emit-mcp`](#agents) | Writes a standalone MCP `server.py` for a bundle. |
| [`skill`](#agents) | Binds and qualifies a skill pulled from the registry. |
| [`pull`](#cloud) | Downloads a packaged workflow bundle by name. |
| [`connect`](#cloud) | Claims a pairing and stores the workspace credential in the keychain. |
| [`login`](#cloud) | Checks an ingest token and stores it in the keychain. |
| [`sanitize`](#cloud) | Writes a redacted copy of a recording or bundle. Never changes the original. |
| [`review-sanitized`](#cloud) | Shows the original and the redacted copy side by side in a local viewer. |
| [`approve-sanitized`](#cloud) | Freezes the reviewed copy as an approved archive. |
| [`materialize-approved`](#cloud) | Rebuilds an approved copy from its archive and approval record. |
| [`validate-hosted`](#cloud) | Binds lint, certification, and a local run to a one-time Cloud challenge. |
| [`push`](#cloud) | Uploads an approved archive to Cloud. |
| [`report-break`](#cloud) | Sends a halted run's diagnostic, with no patient data, to Cloud. |
| [`report-run`](#cloud) | Sends a finished run's summary, with no patient data, to Cloud. |
| [`connector`](#cloud) | Enrolls this computer with Cloud and runs Cloud jobs locally. |
| [`console`](#operate) | Serves a local operator page over bundles, runs, and halts. Read-only unless `--allow-actions`. |
| [`business-decisions`](#operate) | Relays typed business decisions on a customer runner. It never resumes or acts. |
| [`serve-execute`](#operate) | Serves the Execute API locally. Its receipts are signed with a local key (without an OpenAdapt Cloud countersignature). |
| [`service`](#operate) | Runs the unattended on-prem service, with health checks and restart. |
| [`no-outbound`](#operate) | Lists and edits the allow list for strict no-outbound mode. |
| [`at-rest`](#operate) | Inspect device keys and recipients or create a recovery key. |
| [`encrypt`](#operate) | Encrypt a bundle into a new directory. |
| [`exceptions`](#run) | Request a decision from a person and record the answer. |
| [`flight`](#agents) | Record agent actions and hold clicks for review. |
| [`gate`](#check) | Review shadow checks and enable enforcement when ready. |
| [`handoff`](#agents) | Pass a result and receipt to another agent or verify an incoming handoff. |
| [`hooks`](#agents) | Check writes from Claude Code or Codex against a declared contract. |
| [`ledger`](#inspect) | List outcomes, timings, costs and fields per run. |
| [`onboard`](#check) | Build and test a verification pack. |
| [`plan`](#run) | Preview a batch of writes before applying it. |
| [`proxy`](#agents) | Keep credentials separate from the agent that proposes writes. |
| [`readiness`](#check) | Compare a candidate with staff tasks while holding saves. |
| [`wrap-dispatch`](#agents) | Run an admitted task and manage holds when the screen changes. |
| [`serve-reward`](#operate) | Scores training episodes by reading the configured record source. Its receipts are self-signed locally. |

`certify`, `replay`, `run`, and `resume` all accept `--config deploy.yaml`.
`record` and `compile` don't.

## Try it

```bash
openadapt flow demo
openadapt flow tutorial
openadapt flow demo-record --out rec
```

## Record

```bash
openadapt flow record --url URL --out rec                 # browser
openadapt flow record --out rec                           # this computer's desktop
openadapt flow record --backend citrix --out rec          # Citrix client window
```

With no `--url` and no `--backend`, `record` captures on this OS. Main
options: `--param`, `--secret`, `--identifier`, `--task`, `--window`,
`--window-title`, `--browser-cdp-endpoint`, `--until-cmd`, and the surface
options. See [Record a demonstration](../how-to/record.md).

## Build

```bash
openadapt flow compile rec --out bundle --name NAME [--accept-params A,B | --params-from FILE | --no-confirm-params]
openadapt flow induce rec1 rec2 [...] --out program [--name NAME] [--held-out]
openadapt flow for-each bundle --records FILE --out program [--map COLUMN=PARAM] [--max-iterations N]
openadapt flow compose --child NAME=PATH --child NAME=PATH [--handoff A.x=B.y] [--after NAME=PRED] --out DIR
openadapt flow disambiguate program [--interactive | --answers FILE] [--write]
```

See [Build a program from several demonstrations](../how-to/combine-demonstrations.md).

## Inspect

```bash
openadapt flow visualize bundle [--format html|mermaid|json] [-o FILE] [--profile remote-safe]
openadapt flow explain RUN_DIR
```

`visualize --profile` other than `operator-local` removes recorded text,
values, selectors, and URLs from the view.

## Check

```bash
openadapt flow lint bundle [--strict]
openadapt flow scaffold-verifier rec [-o DIR]
openadapt flow bind-record-checks bundle --binding FILE (--check | -o OUT)
openadapt flow check {mark,show,admit}
openadapt flow verify-run --verify verify.yaml --params task.json --run-record RUN.json --baseline before.json --out DIR
openadapt flow countersign {add,verify,disclose,dossier,timestamp-baseline,exceptions,resolve,close,purge}
openadapt flow certify bundle [--policy clinical-write|permissive|FILE] [--config deploy.yaml]
openadapt flow encrypt bundle -o bundle-encrypted
```

`qualify bundle --verify verify.yaml` runs a whole campaign (`qualify
campaign`). The other `qualify` subcommands: `schema`, `init`, `propose`,
`accept`, `admit-local`, `from-demo`, `inspect`, `explain`, `report`,
`set-identity`, `set-risk`, `trust-runner`, `set-effect`, `label`
(`label list`, `label set`, `label remove`),
`business-decision`, `judgment-cases`, `add-case`, `run`, `run-case`,
`drills`, `add-requalification`, and `certify`. See
[Certify and qualify a workflow](../how-to/certify-and-qualify.md),
[Add record checks](../how-to/record-checks.md), and
[Receipts](receipts.md).

## Run

```bash
openadapt flow replay bundle [--url URL] [--run-dir DIR] [--param K=V]
openadapt flow run bundle --profile standard --config deploy.yaml [--qualification-authority-file FILE]
openadapt flow resume RUN_DIR [--require-approval]
openadapt flow approve RUN_DIR [--approver ID] [--resolution OPTION] [--authorize-uncertain-retry]
openadapt flow item-approval show RUN_DIR
openadapt flow item-approval approve RUN_DIR --request-id ID --request-sha256 SHA --decided-by ID --route ROUTE
openadapt flow item-approval decline RUN_DIR --request-id ID --request-sha256 SHA --decided-by ID --route ROUTE
openadapt flow attach-seal RUN_DIR --execution-id ID
openadapt flow triage {plan,approve-batch,decide,calibrate,estimate,eligibility}
```

Main `run` options: `--profile`, `--config`, `--param`, `--params-file`,
`--worklist`, `--policy`, `--durable`, `--dry-run`, `--approval-mode`,
`--approval-wait`, `--approver-policy`, `--approver-webhook`, `--effects-kind`, `--effects-base-url`,
`--allow-model-grounding`, `--hold-on-halt`, `--browser-cdp-endpoint`,
`--cloud-execution-id`, and the surface options. See
[Run a workflow](../how-to/run.md).

## Repair

```bash
openadapt flow teach RUN_DIR --fix FIX --bundle bundle --out bundle-v2
openadapt flow teach-branch --example RUN_DIR FIX --example RUN_DIR FIX --bundle bundle --out bundle-v2
openadapt flow repair {register,list,show,review,campaign,approve,stage,canary,canary-record,rollback,status}
```

See [Handle a halt](../how-to/handle-a-halt.md).

## Agents

```bash
openadapt flow emit-skill bundle --out DIR
openadapt flow emit-mcp bundle --out server.py
openadapt agent serve [--mode sandbox|attended|production] [--bundles DIR] [--runs-dir DIR] [--config YAML]
openadapt agent emit-skill bundle --out DIR [--include-bundle]
openadapt flow jit {status,review,admit,reject,keygen,register,sign-policy}
```

See [Connect an agent](../how-to/connect-an-agent.md).

## Cloud

```bash
openadapt flow sanitize PATH --kind recording|bundle --out DIR
openadapt flow review-sanitized DIR --original PATH
openadapt flow approve-sanitized DIR --original PATH --reviewer ID
openadapt flow push DIR --kind recording|bundle [--validation-attestation FILE]
openadapt flow pull WORKFLOW [--out DIR] [--list]
```

See [Deploy](../how-to/deploy.md#openadapt-cloud).

## Operate

```bash
openadapt flow connector enroll --control-plane-url URL --enrollment-secret SECRET
openadapt flow connector run --control-plane-url URL
openadapt flow business-decisions serve --runs DIR --runner-config runner.toml --profile production
```

`console` needs the `console` extra, `serve-execute` the `execute` extra,
and `serve-reward` the `reward` extra of `openadapt-flow`.

## Surface options

`record`, `replay`, `run`, `resume`, and `qualify run-case` share these:

| Option | Surface |
|---|---|
| `--backend web\|windows\|macos\|linux\|rdp\|citrix` | Which surface to drive |
| `--url`, `--browser-cdp-endpoint`, `--browser-page-url` | Browser |
| `--agent-url` | Windows, through the Windows agent server (replay and run only) |
| `--macos-app`, `--macos-window-title` | macOS |
| `--linux-app`, `--linux-window-title`, `--linux-allow-physical-input` | Linux (replay and run only) |
| `--rdp-host` | RDP over the network (replay and run only) |
| `--rdp-window`, `--rdp-window-title`, `--rdp-readiness-text` | RDP or Citrix client window |
| `--allow-surface-override` | Run on a different surface than recorded; the report records it |
