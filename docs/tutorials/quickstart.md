---
description: Run a local sample, check a saved note and verify its signed receipt offline.
---

# Quickstart

Run a sample clinic workflow on your computer. It uses synthetic records,
makes no model calls and needs no account or API key.

## Read an example in 60 seconds

Open a [sample receipt](https://openadapt.ai/receipts) and check its
signer and outcome. Public receipts hide private field values. In the
[local output below](#what-success-looks-like), compare **Typed** with
**Reopened the record**. The first note matches. The second is missing,
so OpenAdapt stops for review.

<span id="how-long-to-allow"></span>

## Run it

[Install uv](https://docs.astral.sh/uv/getting-started/installation/) and
open a terminal in a writable folder. Expect **3 verified saves and 1
intentional stop** in the controlled test.

Allow **about four minutes after installation**. Two runs with Python
3.12 and Chrome on a shared Apple silicon Mac took 241 and 259 seconds.

```bash
uvx --python 3.12 openadapt@latest quickstart
```

The first run downloads packages and Python 3.12 if needed. It can use
an installed Chrome or Edge browser or download Chromium. Follow the terminal prompts. The browser
runs in the background. Add `--watch` to see it or `--open` to open the
receipt when the run finishes.

<span id="what-happens"></span>

### What success looks like

Excerpts from a local MockMed run with OpenAdapt 1.28.0 and Flow 4.2.0.
The demo deliberately drops one note to test the record check.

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

The last part of the demo interrupts a two-note batch. After restart,
OpenAdapt skips the note it already saved. Check that each appears once.

<span id="read-the-viewer"></span>

## Check the receipt

Open the signed report. Use the terminal link to
`openadapt-quickstart/run-1/seal.html`.
The [receipt viewer](../reference/receipts.md#view-publish-and-claim-a-receipt)
checks the signature offline. Check the signer and the outcome separately. A signed stop still needs review.

Keep this folder private. The offline page embeds an unencrypted copy of
the report. If the directory already exists, the next run uses
`openadapt-quickstart-2`, then `-3` and so on.

To verify from the terminal, use the folder printed by your run.

```bash
uvx --python 3.12 openadapt@latest verify openadapt-quickstart/run-1
```

## Investigate an unexpected stop

After [installing the CLI](#install-the-cli-for-regular-use), inspect
the intentional stop with this command.

```bash
openadapt flow explain openadapt-quickstart/run-looks-fine
```

For an unexpected stop, substitute the run folder printed in your terminal.
If you see `RECONCILIATION_REQUIRED`, reopen the record and check for the
change before retrying.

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
commands. Before working with private data, [configure masking](../security/data-handling.md#scrubbing).
To use your own app, [wrap an agent](../how-to/wrap.md) or
[record a read-only workflow](first-workflow.md).
