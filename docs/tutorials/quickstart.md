---
description: Run a local sample, check a saved note and verify its signed receipt offline.
---

# Quickstart

Run a sample clinic workflow on your computer. It uses synthetic records,
makes no model calls and needs no account or API key.

## Run it

[Install uv](https://docs.astral.sh/uv/getting-started/installation/), open
a terminal in a writable folder and run this command.

```bash
uvx --python 3.12 openadapt@latest quickstart
```

The first run downloads the packages, Python 3.12 if needed and a Chromium
browser if one isn't installed. Follow the terminal prompts. The browser
runs in the background. Add `--watch` to see it or `--open` to open the
receipt when the run finishes.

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

## Install the CLI for regular use

In a [supported Python environment](../reference/compatibility.md), run:

```bash
python -m pip install --upgrade openadapt
openadapt version
openadapt doctor --backend web
```

On macOS you can also use `brew install openadaptai/tap/openadapt`.
Run `openadapt quickstart --more` in the same directory for follow-up
commands. To use your own app, [wrap an agent](../how-to/wrap.md) or
[record a read-only workflow](first-workflow.md).
