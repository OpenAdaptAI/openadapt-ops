---
description: >-
  Stage a form for review, check a signed pack and verify a kernel receipt.
---

# openadapt-kernel

The optional kernel tracks changes that need checking. It can stage a form
for review or submit with a signed, promoted pack. A run starts
`UNVERIFIED`. It reaches `VERIFIED` only after all required changes have
been checked and no unsaved edits remain. An unresolved run escalates.

## Install

```bash
python -m pip install 'openadapt[kernel]'
openadapt kernel --help
```

The standalone package `openadapt-kernel` also provides the
`openadapt-kernel` command. The public code includes tools for building
and checking your own pack. Commercial [Portal Packs](../reference/packages.md#what-the-mit-license-covers)
for specific applications and customer procedures are separate.

## CLI quickstart

Use a test recording from [Chrome Co-Pilot](chrome-copilot.md), synthetic
inputs in `dossier.json` and a test browser listening on the local CDP
port. Draft mode stops before submission.

```bash
openadapt kernel shadow-sync --dir ./recordings --pack-id portal-v1 --out pack.json
openadapt kernel qualify --pack pack.json --evidence ./recordings/run_1/extension_evidence.jsonl
openadapt kernel run --pack pack.json --dossier dossier.json --mode draft --cdp-url http://127.0.0.1:9222
```

For automatic submission, review the [signed pack requirements](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/packages/kernel).
The pack must authorize the target origin and action, carry the
`VERIFIED_AUTOPILOT` stage and verify with `--trusted-pack-pub`.
Use the receipt signer's public key to check a completed run.

```bash
openadapt kernel verify-receipt --receipt receipt.json --pub pub.pem
```

To expose the tools over MCP, run `openadapt kernel serve-mcp --output-root ./mcp-out`.

## Related guides

- [Chrome Co-Pilot extension](chrome-copilot.md): record live browser sessions
  and stage drafts in your signed-in Chrome profile.
- [PREPARE Sign-Off Queue](../cloud/prepare-queue.md): review and sign off
  staged `PrepareCard` items across offices.
- [How a save is checked](../explanation/verification.md): why commit-boundary
  read-back checks refuse unverified saves.
