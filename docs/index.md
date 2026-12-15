---
title: OpenAdapt documentation
description: >-
  The computer-use agent harness for regulated work.
  OpenAdapt masks private fields, enforces approval rules and checks the saved record in the app.
hide:
  - navigation
  - toc
---

<div class="oa-docs-home" markdown>

<section class="oa-hero" markdown>
<div markdown>

<span class="oa-kicker">OpenAdapt Docs</span>

# The <span>computer-use</span> agent harness for <em>regulated work.</em>

<p class="oa-lede">OpenAdapt masks private fields, enforces approval rules and checks the saved record in the app.</p>

[Run the sample](tutorials/quickstart.md){ .md-button .md-button--primary }
[Wrap an agent](how-to/wrap.md){ .md-button }

</div>
<div class="oa-docs-start" markdown>

<div class="oa-terminal-heading"><span>Terminal</span><span class="oa-badge">Local · MIT</span></div>

```bash
uvx --python 3.12 openadapt@latest quickstart
```

[Install uv](https://docs.astral.sh/uv/getting-started/installation/) to run the sample clinic app. It uses synthetic data and needs no account or API key.

<div class="oa-checks">
  <span>After the save</span>
  <ul>
    <li>Check that the form closed with no error.</li>
    <li>Read the saved values on the right record.</li>
    <li>Inspect the signed Ed25519 receipt.</li>
  </ul>
</div>

</div>
</section>

## Choose a starting point

<div class="oa-paths" markdown>

[**Connect an agent** Give Claude Code or Codex a workflow as an MCP tool.](how-to/connect-an-agent.md){ .oa-path }

[**Install Desktop** Record a task on macOS, Windows or Linux.](how-to/desktop.md){ .oa-path }

[**Review a submission** Use the Cloud Prepare queue to approve or reject a held action.](cloud/prepare-queue.md){ .oa-path .oa-approval }

[**Check a save** Decide when to reopen the record and what to compare.](explanation/verification.md){ .oa-path }

[**Read a run result** Find out whether to retry or check the record first.](reference/outcomes.md){ .oa-path }

[**Verify a receipt** Check a signature offline and identify the signer.](reference/receipts.md){ .oa-path .oa-verified }

</div>

## What runs locally

The MIT harness can wrap an agent or run a workflow you [record yourself](tutorials/first-workflow.md).
An admitted program can repeat the task locally without calling a model.
[OpenAdapt Cloud](cloud/index.md) adds team sign-off and audit retention.
[Portal Packs and enterprise agreements](reference/packages.md#what-the-mit-license-covers) are commercial.

[Command reference](reference/cli.md) · [Limits](explanation/limits.md) · [Data handling](security/data-handling.md) · [Release integrity](security/release-integrity.md)

</div>
