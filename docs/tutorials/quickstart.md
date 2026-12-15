---
description: Run a local sample, check a saved note and verify its signed receipt offline.
---

# Quickstart

Run a sample clinic workflow on your computer. It uses synthetic records,
makes no model calls and needs no account or API key.

## Run it

[Install uv](https://docs.astral.sh/uv/getting-started/installation/), open
a terminal in a writable folder and run this command. **Expect one STOPPED
result** in the deliberate failure test. It's part of the demonstration.

```bash
uvx --python 3.12 openadapt@latest quickstart
```

The first run downloads packages and Python 3.12 if needed. It can use
an installed Chrome or Edge browser or download Chromium. Follow the terminal prompts. The browser
runs in the background. Add `--watch` to see it or `--open` to open the
receipt when the run finishes.

### What success looks like

Excerpts from a local MockMed run with OpenAdapt 1.28.0 and Flow 4.2.0.
The faulty server shows a saved message even though the note is missing.

```text
      Typed:                "Follow-up in two weeks"
      After the save:       form closed · no error shown
      Reopened the record:  ✓ Note "Follow-up in two weeks"
      Verdict:              ✓ VERIFIED

[5/6] Run it against a faulty server
      The demo server drops the note but still reports success.
      Typed:                "Recheck blood pressure next month"
      After the save:       form closed · no error shown · "saved" message · note shown
      Reopened the record:  ✗ Note: typed value not found
      Verdict:              ■ STOPPED: a person needs to check the record  20.2s

      After restart:
      1/2  Refer to physical therapy          · SKIPPED: logged as saved before the kill  0.9s
      2/2  Repeat labs before next visit      ✓ VERIFIED  8.2s
      Reopened the records: each note appears once

Total: 4 saves · ✓ 3 VERIFIED · ■ 1 STOPPED · 0 model calls
  Open it: openadapt-quickstart/run-1/seal.html
```

### Read the viewer

Open your own `run-1/seal.html` to inspect the interactive MockMed report.
The annotated screenshot below shows a **different example**, four synthetic
referrals in an OpenEMR test copy.

<div class="oa-annotated" markdown>

![OpenEMR receipt viewer with program map, results and signature in dark mode](../assets/screenshots/receipt-viewer-dark.webp#only-dark){ loading=lazy }
![OpenEMR receipt viewer with program map, results and signature in light mode](../assets/screenshots/receipt-viewer-light.webp#only-light){ loading=lazy }

<span aria-hidden="true">1</span><span aria-hidden="true">2</span><span aria-hidden="true">3</span>
</div>

1. **Program map** shows the sequence of actions. Select a group to inspect its steps.
2. **Outcome** shows what the reopened record confirmed. Referral 4 stopped before saving.
3. **Signature valid** means the signed report is intact. Read the outcome even when the signature checks out.

[Open the browser verifier](https://openadapt.ai/receipts) · [Understand receipts](../reference/receipts.md)

### How long to allow

Two runs in a Python 3.12 environment on a shared Apple silicon Mac
with Chrome installed reported 241 and 259 seconds. These times exclude
installation. Downloads, compilation and other work on the machine can
change the total.

## What happens

1. A script shows OpenAdapt how to add a note in MockMed, the local sample
   app. OpenAdapt repeats the task with a different note.
2. Look for **VERIFIED**. The form closed, no error appeared and the
   reopened record showed the intended note. Compare the typed and
   reopened values in the terminal.
3. A separate check shows **STOPPED** when the reopened record doesn't
   contain the expected value. In your own app, check the record before
   retrying any run marked `RECONCILIATION_REQUIRED`.
4. Watch the runner restart midway through a two-note batch. It checks
   its local log, skips the note it already saved and finishes the second.
   Each note should appear once.

The sample uses made-up names and notes. For your own agent, configure
[local masking](../security/data-handling.md#scrubbing) before working
with private fields.

## Check the receipt

Open `openadapt-quickstart/run-1/seal.html` from the terminal link.
The browser checks the Ed25519 signature offline. Check the signer,
the outcome and how OpenAdapt read the record back. A signature confirms
who signed the report and whether it changed. A signed stop still needs review.

Keep this folder private. The offline page embeds an unencrypted copy of
the report. If the directory already exists, the next run uses
`openadapt-quickstart-2`, then `-3` and so on.

To verify from the terminal, use the folder printed by your run.

```bash
uvx --python 3.12 openadapt@latest verify openadapt-quickstart/run-1
```

## Investigate an unexpected stop

Use the actual output folder printed in your terminal. `recording/` is
the example trace, `bundle/` the compiled workflow, `run-1/` the successful
run, `run-looks-fine/` the intentional stop and `restart/` the batch.
After installing the CLI below, use `openadapt flow explain openadapt-quickstart/run-1`
for the first run or [visualize the bundle](first-workflow.md#4-read-what-it-compiled-into).
If setup stopped before creating a report, check browser installation and
write access first. See [troubleshooting](../how-to/troubleshoot.md).

## Install the CLI for regular use

In a [supported Python environment](../reference/compatibility.md), run:

```bash
python -m pip install openadapt==1.28.0 openadapt-flow==4.2.0
openadapt version
openadapt doctor --backend web
```

On macOS you can also use `brew install openadaptai/tap/openadapt`.
Run `openadapt quickstart --more` in the same directory for follow-up
commands. To use your own app, [wrap an agent](../how-to/wrap.md) or
[record a read-only workflow](first-workflow.md).
