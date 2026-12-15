---
description: Choose an OpenAdapt tool for a browser or desktop task, from local trials to team review.
---

# What OpenAdapt can do

| Task | Starting point |
|---|---|
| Try the harness without connecting an app | [Run the local sample](../tutorials/quickstart.md) |
| Give an agent a browser task | [Wrap an agent](../how-to/wrap.md) with a task file, or try the Run 0 preview |
| Offer a workflow to Claude Code or Codex | [Serve it as an MCP tool](../how-to/connect-an-agent.md) |
| Stage a form in your signed-in browser | [Chrome Co-Pilot](../guides/chrome-copilot.md) |
| Record a desktop task | [Install Desktop](../how-to/desktop.md) and grant recording permissions |
| Repeat a task with changing inputs | [Record a path](../how-to/record.md), then [add parameters or branches](../how-to/combine-demonstrations.md) |
| Require a decision before submission | [Choose an approval mode](../how-to/run.md#3-choose-how-saves-are-approved) or review a staged action in [Cloud Prepare](../cloud/prepare-queue.md) |
| Check a saved entry | [Select the record and fields](../how-to/record-checks.md) or [verify another program's write](receipts.md#check-a-write-that-something-else-made) |
| Review a run offline | [Verify the Ed25519 receipt](receipts.md) and inspect the [outcome](outcomes.md) |
| Recover from a stop | [Resolve the affected item](../how-to/handle-a-halt.md) before approving a repair |

## Surfaces

The runner can work with browser pages, native Windows, macOS and Linux
apps, and RDP or Citrix sessions. [Surface support](../explanation/surfaces.md)
depends on the controls and text the runner can read. A program qualified
for one environment needs review before you move it to another.

## When the app changes

A compiled program can run locally without a model. If the target or
record can no longer be identified, inspect the stop. A person reviews a
[proposed repair](../cloud/review-a-repair.md) before the runner tests it.

## Recording, privacy and proof

Keep [recordings and reports](artifacts.md) inside the approved environment.
Configure [local masking](../security/data-handling.md#scrubbing) and
review any copy you intend to share. See [packages](packages.md) for the
MIT and commercial features.

## Measured results

Read the [test reports by surface](../security/evidence.md) and
[limits](../explanation/limits.md#results-by-surface) for the exact tasks,
environments and results. Evaluate your own workflow on authorized test
records. A reviewer should reopen the records in an independent session
and spot-check the saved fields.
