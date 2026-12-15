---
title: OpenAdapt documentation
description: >-
  The computer-use agent harness for regulated work.
  Configure masking and approvals, then check what the application saved.
hide:
  - navigation
  - toc
---

<div class="oa-docs-home" markdown>

<section class="oa-hero" markdown>
<div markdown>

<span class="oa-kicker">OpenAdapt Docs</span>

# Run your first <em>checked workflow</em>

<p class="oa-lede">Try a local clinic example, wrap your agent or record a task. Configure masking and approvals, then check what the application saved.</p>

[Run the sample](tutorials/quickstart.md){ .md-button .md-button--primary }
[Wrap an agent](how-to/wrap.md){ .md-button }

</div>
<div class="oa-docs-start" markdown>

<div class="oa-terminal-heading"><span>Terminal</span><span class="oa-badge">Local · MIT</span></div>

```bash
uvx --python 3.12 openadapt@latest quickstart
```

[Install uv](https://docs.astral.sh/uv/getting-started/installation/) to run the clinic with synthetic data. No account or API key needed.
Expect [one intentional STOPPED result](tutorials/quickstart.md#what-success-looks-like) when the clinic drops a note.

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

[**Wrap an agent** Let a command drive the browser through OpenAdapt. Start with a JSON task and verifier.](how-to/wrap.md){ .oa-path }

[**Call a workflow** Give an MCP client a program as a tool and read its result.](how-to/connect-an-agent.md){ .oa-path }

[**Record a demonstration** Show a task in a test app, compile the steps and inspect the program.](tutorials/first-workflow.md){ .oa-path }

[**Use Desktop** Capture and inspect work in a graphical interface.](how-to/desktop.md){ .oa-path }

[**Run with checks** Choose a profile, approval mode and method to confirm a save.](how-to/run.md){ .oa-path .oa-verified }

[**Review a submission** Use Cloud Prepare to decide a held action.](cloud/prepare-queue.md){ .oa-path .oa-approval }

</div>

## Follow a note through a checked workflow

The request is to add “Follow-up in two weeks” to Jane Sample's record P1.
Explore what happens when the wrong chart opens or the saved note is missing.

<figure class="oa-diagram-frame oa-map" aria-label="Save a note on P1">
<div class="oa-origins">
<a class="oa-stage" href="how-to/wrap/" data-command="openadapt wrap --task task.json -- COMMAND" data-input="JSON task, verifier, canary inputs and an MCP client" data-outcome="The agent uses a per-run endpoint. Only actions through its tools are checked."><strong>Wrap an agent</strong><small>Agent → browser tools</small></a>
<a class="oa-stage" href="how-to/record/" data-command="openadapt flow record --url URL --out rec" data-input="A disposable app and a demonstration" data-outcome="Keep the trace private and inspect it before compiling."><strong>Record a task</strong><small>Person → demonstration</small></a>
<a class="oa-stage" href="tutorials/first-workflow/" data-command="openadapt flow compile rec --out bundle --name notes" data-input="A recording with reviewed parameters" data-outcome="Test the program and its checks. Unattended reuse needs admission."><strong>Compile the recording</strong><small>Steps → program</small></a>
</div>
<div class="oa-route">
<a class="oa-stage" href="explanation/verification/" data-command="openadapt flow run" data-input="Expected identifier P1 and the open record" data-outcome="Only proceed when the record and proposed note match the request." data-check><strong>Check the record</strong><small>Jane Sample · P1</small></a>
<a class="oa-stage" href="cloud/prepare-queue/" data-command="openadapt flow item-approval show RUN_DIR" data-input="Local approval request or a separately staged Prepare action" data-outcome="A reviewer may authorize the exact proposal. Prepare only receives staged actions." data-after><strong>Review if required</strong><small>Optional Cloud Prepare</small></a>
<a class="oa-stage" href="how-to/run/" data-command="openadapt flow run" data-input="Matching record, proposed note and any required approval" data-outcome="Wait for the form to close and look for errors. A success message alone is insufficient." data-after><strong>Submit</strong><small>Save one triage note</small></a>
<a class="oa-stage" href="how-to/record-checks/" data-command="openadapt flow explain RUN_DIR" data-input="The intended note and the reopened record" data-outcome="Compare the exact note and count new entries. An uncertain save needs investigation." data-after><strong>Check saved values</strong><small>Reopen P1</small></a>
</div>
<div class="oa-results">
<a class="oa-stage" href="reference/receipts/" data-command="openadapt verify RUN_DIR" data-input="A local receipt and trusted public keys" data-outcome="The note appears once on P1. Check the signature and recorded outcome separately." data-case="correct"><strong>Confirmed</strong><small>View receipt</small></a>
<a class="oa-stage" href="how-to/handle-a-halt/" data-command="openadapt flow explain RUN_DIR" data-input="The task names P1 but the screen shows P2" data-outcome="Submission is blocked. Check the whole run for earlier writes before starting again." data-case="wrong"><strong>Stopped before saving</strong><small>Wrong record · P2</small></a>
<a class="oa-stage" href="reference/outcomes/#transaction-outcomes" data-command="openadapt flow explain RUN_DIR" data-input="The app accepted Submit but the reopened record did not confirm the note" data-outcome="Keep the request ID. Reconcile the record with a person before any retry." data-case="uncertain"><strong>Save could not be confirmed</strong><small>Check before retrying</small></a>
</div>
<figcaption class="oa-diagram-caption">Start with a wrapped agent or compile a demonstration. A wrong record stops the save. After submission, check the saved note before retrying.</figcaption>
</figure>

Flow `run` defaults to per-item approval. Cloud dispatch skips that local
prompt. [Prepare](cloud/prepare-queue.md) holds only explicitly staged actions.
[Masking](security/data-handling.md#scrubbing) needs setup. A valid signature
can accompany a stop. Read the [outcome](reference/outcomes.md) before retrying.

## What runs locally

The MIT harness can wrap an agent or run a workflow you [record yourself](tutorials/first-workflow.md).
An admitted program can repeat the task locally without calling a model.
[OpenAdapt Cloud](cloud/index.md) adds team sign-off and audit retention.
[Portal Packs and enterprise agreements](reference/packages.md#what-the-mit-license-covers) are commercial.

[Deployment](how-to/deploy.md) · [Security](security/index.md) · [Independent acceptance tests](security/engagements.md) · [Book a workflow test](https://openadapt.ai/book#test)

[Command reference](reference/cli.md) · [Limits](explanation/limits.md) · [Data handling](security/data-handling.md) · [Release integrity](security/release-integrity.md)

</div>
