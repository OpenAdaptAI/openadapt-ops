---
title: OpenAdapt documentation
description: >-
  The computer-use agent harness for regulated work.
  OpenAdapt checks what browser and desktop agents save.
hide:
  - navigation
  - toc
---

<div class="oa-docs-home" markdown>

# Check what your agent saved

<p class="oa-lede">Run a local clinic demo. OpenAdapt adds a note, reopens the patient's chart and compares the saved text with the note it typed.</p>

```bash
uvx --python 3.12 openadapt@latest quickstart
```

The demo uses synthetic data and makes no model calls. You need
[uv](https://docs.astral.sh/uv/getting-started/installation/), but no
account or API key.

Expect **3 verified saves and 1 intentional stop**. Allow about four
minutes after installation.

[**Read the results**](tutorials/quickstart.md#what-success-looks-like) · [Inspect a sample receipt](https://openadapt.ai/receipts)

## Try your own task

- [Wrap an existing agent](how-to/wrap.md)
- [Check a Python tool's results](how-to/connect-an-agent.md#wrap-a-python-tool)
- [Record a browser workflow](tutorials/first-workflow.md)

See [how OpenAdapt checks a save](explanation/verification.md#example-of-saving-a-triage-note).
Before using it in production, review the [limits](explanation/limits.md)
and [release status](security/release-integrity.md).

</div>
