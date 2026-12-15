---
description: >-
  Define which values to check in the app and how to read them after saving.
---

# Add record checks

Start with the steps staff use after a save. Identify the record, check
that the form closed without an error and compare each required value.
If staff reopen the record, [show OpenAdapt how](#show-how-youd-reopen-and-check-the-record).

The program declares what must change and can set `minimum_readback`.
The deployment file tells Flow how to check it. Standard and Regulated
refuse unchecked writes. Demo can allow them with
`--approve-unverified-writes` and ends `COMPLETED_UNVERIFIED` at best.

## 1. Draft the check from the recording

```bash
openadapt flow scaffold-verifier rec --out checks/
```

`scaffold-verifier` takes a recording or a compiled bundle, finds the steps
that look like saves, and writes a draft `checks/effect_contract.yaml`. The
draft verifies nothing until a person who knows the app fills in every
`TODO`: which record each save must create or change, and where that record
can be read. A check must select the record by the identifier the run works
on, such as the patient id, so another record can't satisfy it.

## 2. Say where the record lives

For an in-place edit, choose a region that shows the saved value after
the view settles. Put the region in the deployment file's
[`effects` section](../reference/configuration.md#effects).
Replace these example coordinates with the region on your screen.

```yaml
effects:
  kind: onscreen
  readback_region: [410, 212, 180, 24]
  readback_min_ratio: 0.9
```

## 3. Pick the strongest check you can reach

Choose a check that meets the [profile requirements](../explanation/verification.md#what-each-result-needs).
Use `effects.candidates` for multiple methods. Flow selects the strongest
available check for each write.

### Check a bounded region on the current screen

Use `same_screen` for an edit that stays on the same page or a submission
that a reload could repeat. It checks the expected value once the view
settles. This can meet Standard. Regulated requires at least a separate
session.

<span id="reload-the-record-page-in-the-same-session"></span>

### Reload or reopen in the same session

When a web page supports safe, idempotent `GET` reloads, OpenAdapt can perform
a **fresh page reload** (`fresh_reload`, `checked_how: "reopened"`), discarding
client-side form memory and reading the record back from the server's rendered
response:

- No second account, API token, or database credential is required.
- A confirmed `fresh_reload` check reaches `VERIFIED` under `Standard` (unless
  `minimum_readback` requires `separate_session` or `system_of_record`) and
  records `checked_how: "reopened"` on the report and receipt.
- Skip `fresh_reload` on non-idempotent `POST` pages or multi-step wizards
  where a reload would re-submit or lose wizard progress; use `same_screen`,
  `ui_readback`, or a backend verifier instead.
- If the reloaded page omits the expected field or shows a different record,
  the run stops with `RECONCILIATION_REQUIRED` and refuses a blind retry.

### Read the record page in a separate session

Use `ui_readback` (`checked_how: "separate_session"`, Tier 2) when you want a
check outside the acting session without an API or database connection,
including as the minimum floor under the `Regulated` profile. Configure it with
a separate read-only account, so the check never uses the session that
performed the action:

```yaml
effects:
  kind: ui_readback
  ui_readback:
    record_url: "https://app.example.org/patients/{patient}/encounters"
    url_params: { patient: { param: patient_id } }
    sign_in:
      url: https://app.example.org/login
      username_selector: "#username"
      password_selector: "#password"
      submit_selector: "button[type=submit]"
      signed_in_selector: "#user-menu"
      username_env: APP_READER_USERNAME
      password_env: APP_READER_PASSWORD
    ready_selector: "#encounters"
    empty_selector: "#no-encounters"
    row_selector: "tr.encounter"
    fields:
      id: { attribute: data-id }
      note: { selector: "td.note", attribute: title }
    identity:
      reader: { selector: "#patient-mrn" }
      value: { param: patient_id }
      field: patient_id
```

After it signs in, the session can only read: requests other than GET, HEAD,
and OPTIONS are refused, which makes the read uncertain and stops the run.
`read_post_paths` lists read endpoints that use POST. Read full values from
attributes where the page shortens text, declare `empty_selector`, and set
the effect's `timeout_s` above any replica lag; each of those otherwise
stops the run. A field's `date_format` and `casefold` change how it's
compared. Single sign-on and multi-factor sign-in aren't supported.

A confirmed `ui_readback` counts as the record check while each save is
approved (`each_item`, the default). Under `problems_only`, a save checked
only this way still goes to a person.

### Show how you'd reopen and check the record

When a desktop, RDP, or Citrix app supports closing and reopening a record by
its identifier, you can demonstrate a Tier 3 (`reopened`) or Tier 2
(`fresh_session`) check directly:

```bash
openadapt flow record --with-check --out rec ...
```

After the action, Flow prompts "Now show how you'd check it saved." When you
stop, it lists the recorded events and asks where the check starts and which
regions show the values you typed. It writes them to `check.json` beside the
recording. For a recording made without `--with-check`, write the same file
with `check mark`:

```bash
openadapt flow check mark rec --start-event 14 --field patient_id=410,212,180,24
```

This demonstrated reopen path expects a state-reset step: a reload, a new
search, or a window closed and reopened. Flow recognizes those from the
recording. Name one it can't recognize, such as a click on the browser's reload
button or a fresh sign-in, with `--reset KIND@EVENT`, where `KIND` is `reload`,
`new_search`, `reopen_window`, or `fresh_session`. `compile` refuses a
demonstrated reopen check with no reset, a marked region that doesn't show the
typed value, or a check that types a secret. When reopening is not possible or
not idempotent, use a bounded `same_screen` check (`effects.kind: onscreen`)
instead.

A compiled check confirms nothing until a person admits it, at a terminal:

```bash
openadapt flow check show bundle
openadapt flow check admit bundle
```

`check admit` prints each check, its reset, and its fields, and asks you to
type `admit`. It records who admitted it, when, and a digest of the check, so
a check that changes needs admitting again. An admission in the name of an
agent or a service is refused.

At run time the check replays the navigation with this run's values and reads
each field from the page structure where the app exposes it (browser,
macOS, Linux), or by OCR (always on RDP and Citrix). Each field is compared
by kind, inferred from the typed value or set with `--kind PARAM=KIND`:

| Kind | Compared after | Matches |
|---|---|---|
| `text` | lowercasing and collapsing whitespace | `Chest pain` and `chest  pain` |
| `code` | lowercasing and removing spaces, hyphens, dots, and slashes | `MG-44-08` and `mg4408` |
| `date` | reading it as a calendar date | `Mar 4, 2026` and `2026-03-04` |
| `currency` | reading it as an amount | `$1,250.00` and `1250` |

A numeric date such as `03/04/2026` is uncertain unless `--date-order`
sets `dmy` or `mdy`. A blank or unreadable field stops the run.

### Write your own verifier

A package can add an `effects.kind` by registering a factory under the
`openadapt_flow.effect_verifiers` entry-point group. A plugin can't replace a
built-in kind. See the
[effect-verifier kit](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/docs/EFFECT_KIT.md#shipping-your-own-adapter-plugin-sdk).

## 4. Attach the checks to the compiled program

Create `record-checks.yaml` beside the bundle. The draft in
`checks/effect_contract.yaml` is a worksheet. Binding requires a different schema.
Copy its reviewed `deployment.effects` into `deploy.yaml` under `effects`.
For each draft `effects[].step_id`, find the actual save in the compiled
bundle and copy its step ID and intent. Use the compiled workflow name.
Convert the draft record selector to `match` using run parameters, and
each required postcondition to a field comparison.

For example, suppose `step_012` creates a claim identified by `code`
from `claim_no`. The draft requires one new record and a matching member
number. Save this complete binding for that bundle, substituting your own
names, IDs, fields and exclusions.

```yaml
schema: openadapt.record-check-binding/v1
workflow_name: claim-intake
steps:
  - step: step_012
    intent: "click 'Save'"
    effects:
      - {kind: record_written, match: {code: {param: claim_no}}, expected_count: 1, count_new_only: true}
      - {kind: field_equals, match: {code: {param: claim_no}}, field: member_no, value: {param: member_no}}
not_compared:
  visit_note: "free text the system stores in a different form"
```

Check coverage before writing the new bundle.

```bash
openadapt flow bind-record-checks bundle --binding record-checks.yaml --check
openadapt flow bind-record-checks bundle --binding record-checks.yaml --out bundle-checked
```

Rules the command enforces:

- Each save needs a check that proves something changed (`record_written`
  with `count_new_only`, or `exact_new_set`).
- Each check selects its record through a run input.
- Every typed input is either compared by a check or listed under
  `not_compared` with a reason. `--check` prints that coverage and writes
  nothing.
- A check can't reference a secret.

With `--out`, it writes a new bundle and leaves the original unchanged.
Binding changes the program, so an earlier certification or qualification no
longer applies to the new bundle.

## 5. Confirm coverage

```bash
openadapt flow lint bundle-checked
```

`lint` reports, for every step that changes a record, whether it declares a
record check and which check level it reaches (surfacing same-screen checks so
you can raise `minimum_readback` where needed).

## Next

[Certify and qualify the workflow](certify-and-qualify.md).
