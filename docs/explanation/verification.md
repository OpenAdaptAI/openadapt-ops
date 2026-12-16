---
description: Check a saved record in the app, choose a read-back method and understand when a run stops.
---

# How a save is checked

Start with the check a careful operator would make. Before submitting,
match the identifier in the form to the intended record and review the
values. After saving, check that the form closed, no error appeared and
the saved values are visible on that record. Reopen it if that's how
staff normally confirm the change.

For an in-place edit, wait for the cell or control to settle and compare
its value. Avoid refreshing a page if that could repeat the submission.

## Example of saving a triage note

The request is to add “Follow-up in two weeks” to Jane Sample's record P1.
Choose a scenario to see which checks run and what to do next.

<figure class="oa-diagram-frame oa-map" aria-label="Save one note">
<div class="oa-route">
<a class="oa-stage" href="../../how-to/handle-a-halt/" data-command="openadapt flow run bundle" data-input="Record identifier from the request" data-outcome="If P2 is open, stop before submitting." data-check><strong>Check the record</strong><small>Jane Sample · P1</small></a>
<a class="oa-stage" href="../../how-to/record-checks/" data-command="openadapt flow lint bundle" data-input="Expected patient, encounter type and note" data-outcome="Check that required fields are covered by the workflow." data-after><strong>Compare fields</strong><small>Follow-up in two weeks</small></a>
<a class="oa-stage" href="../../how-to/run/#3-choose-how-saves-are-approved" data-command="openadapt flow item-approval show RUN_DIR" data-input="The filled form and approval policy" data-outcome="If approval is required, hold the exact change for a decision." data-after><strong>Review</strong><small>Before the click</small></a>
</div>
<div class="oa-route" data-after>
<a class="oa-stage" href="../../how-to/run/" data-command="openadapt flow run bundle" data-input="The reviewed note on record P1" data-outcome="Check for a closed form and no error. Avoid a second click."><strong>Save once</strong><small>Watch for errors</small></a>
<a class="oa-stage" href="../../how-to/record-checks/" data-command="openadapt flow check show bundle" data-input="A demonstrated safe route back to P1" data-outcome="Inspect the record check and compare against a fresh view where required."><strong>Reopen P1</strong><small>Read saved fields</small></a>
<a class="oa-stage" href="../../reference/outcomes/" data-command="openadapt flow explain RUN_DIR" data-input="Note, record ID, entry count and required check level" data-outcome="Only a match at the required level confirms this save. Reconcile uncertain writes."><strong>Compare</strong><small>One matching note</small></a>
</div>
<div class="oa-results">
<a class="oa-stage" href="../../reference/receipts/" data-command="openadapt verify RUN_DIR" data-input="A local receipt and trusted public keys" data-outcome="The note appears once on P1. Check the signature and recorded outcome separately." data-case="correct"><strong>Confirmed</strong><small>How to read the receipt</small></a>
<a class="oa-stage" href="../../how-to/handle-a-halt/" data-command="openadapt flow explain RUN_DIR" data-input="The task names P1 but the screen shows P2" data-outcome="Submission is blocked. Check the whole run for earlier writes before starting again." data-case="wrong"><strong>Stopped before saving</strong><small>Wrong record · P2</small></a>
<a class="oa-stage" href="../../reference/outcomes/#transaction-outcomes" data-command="openadapt flow explain RUN_DIR" data-input="The note is missing when you reopen P1" data-outcome="Keep the request ID. Have a person check the record before any retry." data-case="uncertain"><strong>Save could not be confirmed</strong><small>Check before retrying</small></a>
</div>
<figcaption class="oa-diagram-caption">A wrong record stops submission. If the note is missing after submission, check the record before retrying.</figcaption>
</figure>

Start with the checks your staff use today. Some policies and the [released agent wrapper](../how-to/wrap.md) require an additional record source.

## How strong a read-back is

The run report records how OpenAdapt checked the change in `checked_how`.
If a workflow makes several changes, the summary shows the weakest check
across those changes.

| `checked_how` | What OpenAdapt reads | Flow tier |
|---|---|---|
| `same_screen` | A defined part of the settled view, such as an edited cell | 4 |
| `reopened` | The record after a safe reload or a new search in the same session | 3 |
| `separate_session` | The record in another signed-in, read-only session | 2 |
| `system_of_record` | An optional independent source the organization provides, such as a report, file export or read-only API | 1 |
| `unchecked` | No check confirmed the action | None |

[Add record checks](../how-to/record-checks.md) describes how to select the
record, declare expected fields and demonstrate the steps to reopen it.

## What each result needs

A check returns `confirmed` when the expected values match, `refuted` when
they disagree and `indeterminate` when it can't tell. The last two stop
the run. Only changes confirmed at the required level count toward
`VERIFIED`.

- **Standard** accepts a confirmed screen check unless the workflow sets
  a higher `minimum_readback`.
- **Regulated** requires at least a separate session. The `regulated`
  policy pack can require Tier 1. A confirmed check below the required level
  yields `COMPLETED_UNVERIFIED` with `below_minimum: true`.
- **Formal qualification and Cloud countersigning** have separate
  requirements. See [qualification](../how-to/certify-and-qualify.md)
  and [receipts](../reference/receipts.md).

The [Run 0 preview](../how-to/run-0-preview.md) reports `READ_BACK` for an attended screen check.
It doesn't assign a production profile or admit a workflow.

## What a record check catches

A check covers the fields you chose. For a new note, compare the record
identifier, the note text and the number of new entries. To evaluate a
workflow, have an independent session reopen the record in the app. Ask a
person to spot-check results and include stops in the count.

## How a save is approved

Approval happens before the action. It authorizes the proposed change.
The record check happens afterward and establishes what changed.

- `each_item` waits for someone to approve the filled form before each save.
- `problems_only` sends exceptions to a person once the workflow qualifies
  for this mode.
- `not_gated` skips the per-item prompt.

Local Flow `run` defaults to `each_item`. Cloud dispatch uses `not_gated`.
Only separately staged actions wait in Prepare.

See [approval settings](../how-to/run.md#3-choose-how-saves-are-approved)
and [Cloud Prepare sign-off](../cloud/prepare-queue.md).

## Why stopping is the default

If the check times out after submission, the app may already have made the
change. On `RECONCILIATION_REQUIRED`, open the record and resolve the
uncertainty before trying again. Base that decision on the whole run's
[transaction outcome](../reference/outcomes.md), even if the last step
didn't send a save.

### Programmatic verification (`openadapt.verify`)

For writes made by a Python agent, use `Contract`, `begin_write` and
`verify_write` from `openadapt.verify`. Inspect held writes with
`openadapt verify ledger list` before releasing or retrying them.
