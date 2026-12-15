---
description: Try the upcoming attended browser run, task drafts and pinning from a pinned source checkout.
---

# Try the Run 0 preview

!!! warning "Source preview only"
    These commands are from `main` at [PR #2988](https://github.com/OpenAdaptAI/OpenAdapt/pull/2988).
    They can change. For OpenAdapt 1.28.0 with Flow 4.2.0 use the
    [released JSON starter](wrap.md).

## Install in isolation

Use Git, Python 3.12 and a new directory, separate from the released CLI.
In a POSIX shell run

```bash
git clone https://github.com/OpenAdaptAI/OpenAdapt.git
cd OpenAdapt
git checkout --detach 570d10d2294e5f7f02b3c2afc844c4e240eef7f8
python3.12 -m venv .preview
source .preview/bin/activate
python -m pip install . ./packages/flow
playwright install chromium
openadapt wrap --help
```

The version number can match the release. Check that help lists `--url`. For private data, first configure
[local masking](../security/data-handling.md#scrubbing).

## Run 0 without a task file (preview)

The command form is `openadapt wrap --url <URL> -- <agent>`. Use an
interactive terminal, an installed and signed-in agent, and a test account.
Specify identifying text with `--on-screen` or supply a nonempty `--param`.
With inputs alone the check confirms only what was typed
(`right_record: inputs_only`).

Replace the example host with your test portal. Use a record
that shows the invoice number in its form and a field named `status` on its
detail page.

```bash
openadapt wrap --url https://portal.example.com/invoices \
  --instruction "Submit invoice {invoice}" --param invoice=INV-1042 \
  --on-screen INV-1042 --expect status=Submitted \
  --reopen-url 'https://portal.example.com/invoices/{invoice}' \
  --draft-out invoice.draft.yaml -- claude
```

Replace `-- claude` with `-- codex` to use Codex. You can also pass a
prompt after the separator, such as `-- claude -p "Submit the test invoice"`.
Keep private data out of command arguments and shell history.

1. OpenAdapt limits browser actions to the task's origin (scheme, host and
   port). The agent can type the supplied inputs and allowed text.
2. Before each save, check the record and values at **Send this save? [y/N]**.
   Press Enter to decline. A mismatch stops the action.
3. Check that the form closed, no error appeared and the intended values
   are visible. OpenAdapt opens the record in a second, read-only tab.
   `--reopen-url` lets it compare the same page before and after the save.
   Otherwise it reopens the page reached after saving.
4. Read the JSON result. `READ_BACK` means the expected fields matched,
   no typed value was missing and the page showed a change. This attended
   check leaves `verified: false`. It doesn't compile or admit a program.

An off-origin reopen URL is refused. If the browser follows a redirect to
an undeclared origin, OpenAdapt discards that page and reports `UNCHECKED`.
The browser may still send the redirected request. Use network controls if
you must block all outbound traffic. Local demo calls and loopback REST
and GraphQL checks bypass HTTP proxies.

### Local masking and per-run MCP access

Install the [privacy extra](../security/data-handling.md#scrubbing) and
require scrubbing before using sensitive data. With scrubbing active, the
agent sees local placeholders for record identifiers and inputs. OpenAdapt
resolves them when typing. The command runs with your user permissions
and may contact its own model provider.

OpenAdapt starts a loopback MCP endpoint for this run. It offers `observe`,
`click`, `type_text`, `press_key`, `scroll` and `finish`. OpenAdapt handles
the save prompt and read-back. No manual MCP JSON setup is needed.

| Client | Temporary configuration |
|---|---|
| Claude Code | A private `0600` file holds the endpoint and bearer header. OpenAdapt passes `--mcp-config` and `--strict-mcp-config`. |
| Codex | A `0600` profile under `CODEX_HOME` references the token by environment variable. With an existing profile, OpenAdapt uses `-c` overrides. |

The task goes to standard input. The token stays off the command line.
OpenAdapt removes the temporary config when the command exits.

## Create a task (preview)

Choose one starting point.

- **From a run**, add `--learn` to write `.openadapt/tasks/<name>.draft.yaml`
  after an approved save. `--draft-out` picks a path and implies `--learn`.
  The recorder's `draft.py` builds the file from the browser trace and your
  options. It ignores agent messages. Inspect the draft for sensitive
  values, unexpected origins and incomplete checks before sharing it.
- **From scratch**, run `openadapt wrap init` to create `task.yaml`.
  Fill in the `TODO` entries in your editor. To supply the instruction,
  URL and output file up front, use the example below.

```bash
openadapt wrap init "Submit invoice {invoice}" \
  --url https://portal.example.com/invoices --out invoice.draft.yaml
```

Replace the generated `on_screen` and `expect` entries with the identifier on
your test form and the fields you can read after saving. For example:

```yaml
on_screen:
  - INV-1042
expect:
  status: Submitted
```

Test the draft interactively:

```bash
openadapt wrap --task invoice.draft.yaml --param invoice=INV-1042 -- codex
```

Tasks accept `.yaml`, `.yml` or `.json` up to 64 KiB. Use one document
with unique keys. The CLI reports the path, an error code and a suggested
fix without printing input values.

| Code | Next step |
|---|---|
| `TASK_FILE_NOT_FOUND` / `TASK_FILE_EXISTS` | Check the path. Choose another `--out` or use `--force` only to replace an existing starter. |
| `INVALID_TASK_YAML` / `DUPLICATE_TASK_KEY` | Use string keys, remove merge keys and keep one definition of each key. |
| `INVALID_TASK_KEYS` / `TASK_HAS_TODO` | Compare with `openadapt wrap init --out example.yaml`. Fill in the instruction and record text. |
| `ON_SCREEN_REQUIRED` | Identify the record with `--on-screen` or supply the task inputs. |
| `REOPEN_URL_OUT_OF_SCOPE` | Use a record URL on the allowed origin. Check the record manually if you already approved the save. |
| `PIN_NEEDS_CANARY` | Add a set of safe `canary_params` for a test save in the test tenant. |
| `DRAFT_NOT_PINNED` | Run the draft with a person present and review it before pinning. |

## Pin a reviewed task (preview)

```bash
openadapt wrap pin invoice.draft.yaml --person "Your Name"
```

Review the origins, allowed values, checks and changes since the last pin.
Type `y` at the terminal to confirm. Piped input is refused. The command
writes `invoice.yaml` with `status: pinned` and the lockfile
`invoice.yaml.sha256`. A filename without `.draft` is pinned in place.

Keep both files under review. Each load checks the exact bytes. On
`TASK_CHANGED`, inspect the diff and pin again only if you accept the
change. Anyone able to replace both files can replace the hash too.

Pinning approves the task definition. A `ui_readback` task still needs
a person at each run (`SCREEN_TASK_ATTENDED_ONLY`). Unattended
`wrap run` requires a separate admission with a supported record verifier
(`rest`, `sql` or `fhir`) and safe canary inputs.

## Decide whether to retry

- **`APP_UNREACHABLE`** means the app never opened and the agent never
  started. Check the URL, start the app or run `playwright install chromium`
  if the browser is missing. Retry the same command.
- **`RECONCILIATION_REQUIRED`** means a save may have gone through. Reopen
  the record in the app and compare it with the intended change before
  retrying. Keep the original request ID while investigating. A new ID
  can duplicate the submission.
- **`READ_BACK_MISSING`, `READ_BACK_MISMATCH` or `UNCHECKED`** after
  Run 0 also require a person to check the record. A draft file alone
  says nothing about whether a save succeeded.
