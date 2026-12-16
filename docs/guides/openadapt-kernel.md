---
description: >-
  Stage a form for review, check a signed pack and verify a kernel receipt.
---

# openadapt-kernel

Use the kernel to prepare a draft in a browser and review it before
submitting. A run starts `UNVERIFIED`. It reaches `VERIFIED` only after
all required changes have been checked and no unsaved edits remain.

## Install

Use a fresh Python 3.11 or newer environment. The launcher in OpenAdapt
1.28.0 selects an older kernel. Install the standalone package for these
commands.

```bash
python -m pip install 'openadapt-kernel[browser]==0.2.0'
openadapt-kernel --help
```

<span id="cli-quickstart"></span>

## Prepare a test recording

[Record a test form in Chrome](chrome-copilot.md#record-a-test-form).
Save the synthetic inputs as a JSON object in `dossier.json` beside the
recording. Use the field names and values you entered. The kernel looks
for both files in the same directory.

```text
recordings/
  run_1/
    extension_evidence.jsonl
    dossier.json
```

Check the contents too. The kernel needs the entered fields and page text
from before and after the save. A log of clicks and network requests alone
is insufficient. If your recording lacks these values, use the example
below to try the offline commands.

??? example "Synthetic inputs for the offline check"
    These files use the [kernel test form](https://github.com/OpenAdaptAI/OpenAdapt/blob/openadapt-kernel-v0.2.0/packages/kernel/tests/test_copilot_e2e.py).
    Save each JSONL event on its own line in `extension_evidence.jsonl`.

    ```jsonl
    {"kind":"pre_write","text":"New Home Quote Form"}
    {"kind":"input","frame_origin":"https://portal.example","field":"policy_number","value":"POL-101"}
    {"kind":"input","frame_origin":"https://portal.example","field":"postal_code","value":"74103"}
    {"kind":"readback","text":"QUOTE_CONFIRMED REF=QT-101 POLICY=POL-101 ZIP=74103"}
    ```

    Save the matching inputs in `dossier.json`.

    ```json
    {"policy_number":"POL-101","postal_code":"74103"}
    ```

## Build and check the pack

From the directory containing `recordings/`, build a pack of instructions
for the form. Check it against the recorded page before and after the save.

```bash
openadapt-kernel shadow-sync \
  --dir recordings --pack-id portal-v1 --out pack.json

openadapt-kernel qualify \
  --pack pack.json \
  --evidence recordings/run_1/extension_evidence.jsonl
```

Check that `sessions_ingested` is 1 for this example and `qualified` is
true. If the recording lacks the page text from before submission,
supply that text with `--pre-text` or record the task again.

## Review a draft before submitting

Use a form that matches the pack's fields. Open only that form in a
separate test browser that accepts Chrome DevTools
Protocol connections at `http://127.0.0.1:9222`. Draft mode stops before
submission. Check the account, record and proposed values in the browser.

```bash
openadapt-kernel run \
  --pack pack.json \
  --dossier recordings/run_1/dossier.json \
  --mode draft \
  --cdp-url http://127.0.0.1:9222
```

Look for `READY_FOR_HUMAN_COMMIT`. Check that the form still awaits your
decision. This result doesn't confirm a save.

Automatic submission requires a [signed pack](https://github.com/OpenAdaptAI/OpenAdapt/tree/openadapt-kernel-v0.2.0/packages/kernel)
that authorizes the origin and action, has reached `VERIFIED_AUTOPILOT`
and passes verification with `--trusted-pack-pub`.

## Verify an existing signed receipt

You need a signed kernel receipt (`receipt.json`) and the signer's trusted
public key (`pub.pem`). Obtain the key independently. The draft commands
above don't create either file.

```bash
openadapt-kernel verify-receipt --receipt receipt.json --pub pub.pem
```

Check `valid` for the signature and read `outcome` to see what happened.

## Related tools

- Expose the kernel over MCP with `openadapt-kernel serve-mcp --output-root ./mcp-out`.
- [Review proposed submissions](../cloud/prepare-queue.md) with your team.
- [Check what the application saved](../explanation/verification.md).
- [Compare the MIT tools and commercial Portal Packs](../reference/packages.md#what-the-mit-license-covers).
