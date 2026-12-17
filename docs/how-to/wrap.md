---
description: Run a local MCP agent on MockMed, inspect the record and repeat the task with a new input using OpenAdapt 1.28.0 and Flow 4.2.0.
---

# Wrap an agent

Use **OpenAdapt 1.28.0 with Flow 4.2.0** to let a command drive a browser
through OpenAdapt's tools. This example runs a Python agent against a
disposable clinic app. It needs no account or model key. It makes real
writes to a synthetic database on your machine.

Already have a program to call as a tool? [Connect an MCP client](connect-an-agent.md).
Looking for URL-first wrapping or YAML? See the separate [Run 0 preview](run-0-preview.md)
on `main`. The release parses JSON only.

## 1. Install the released CLI

Use Python 3.12, a new private directory and two interactive terminals.
In the first terminal, run these commands in a POSIX shell.

```bash
mkdir wrap-example
cd wrap-example
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install openadapt==1.28.0 openadapt-flow==4.2.0 openadapt-agent==2.3.0 mcp==2.3.0
python -m playwright install chromium
openadapt version
openadapt wrap --help
```

On Windows use `py -3.12 -m venv .venv` and `.\.venv\Scripts\Activate.ps1`
in PowerShell. The install and wrapper commands are the same.

## 2. Save three files and start the app

Download [task.json](../assets/wrap-example/task.json){ download }
· [agent.py](../assets/wrap-example/agent.py){ download }
· [sample_app.py](../assets/wrap-example/sample_app.py){ download }
into `wrap-example`, or copy the complete files below. Keep the filenames
exactly as shown. The launcher imports MockMed from the installed package.

### task.json

```json
--8<-- "docs/assets/wrap-example/task.json"
```

`on_screen` identifies the chart before saving. The REST verifier reads
the clinic's records separately. The first save and the canary (a test
save with a different note) must each create a matching Triage encounter
for `p1` in a fresh copy of the sample. The release requires nonempty
`canary_params` and a supported record verifier. A screen check alone cannot satisfy this wrapper.

??? example "agent.py"
    ```python
    --8<-- "docs/assets/wrap-example/agent.py"
    ```

??? example "sample_app.py"
    ```python
    --8<-- "docs/assets/wrap-example/sample_app.py"
    ```

Start the sample in the first terminal and leave it running.

```bash
python sample_app.py
```

Open `http://127.0.0.1:8765/api/db` in your browser. Confirm that
`records` is empty. If port 8765 is busy, stop here and choose a free
port in the launcher and **both** URLs in the task.

MockMed uses a single demo key to prevent duplicate submissions. Flow
requires this key for the sample's write policy. Between saves, clear
**only this disposable clinic** as directed below. Otherwise MockMed
returns the previous encounter and the next check fails.

## 3. Review the task and the test save

In the second terminal, open the same `wrap-example` folder and activate
the same environment with `source .venv/bin/activate` or the PowerShell
command above. Use your name in place of the example reviewer.

```bash
openadapt wrap --task task.json --param note="Synthetic follow-up" --key-dir keys --runs-dir runs --person "Demo Reviewer" -- python agent.py
```

1. At **Allow it?**, check the local origin, Jane Sample, MRN P1, the
   allowed input and the single Triage save. Type `y` only if correct.
   This authorizes one save before the agent starts.
2. Refresh `/api/db` after the agent saves. Look for `Synthetic follow-up`.
   Check the proposed fields, including `patient_id = p1`, `type = Triage`
   and `note = {param: note}`. Compare the canary input in `task.json`.
   Compilation can take several minutes.
3. At **Admit this program if its test save verifies?**, pause. In the
   **first** terminal, type `reset` and press Enter. Wait for
   `Sample cleared.` and refresh `/api/db` to confirm `records` is empty.
4. Return to the second terminal and type `y` to allow the test and
   admission if it passes. Watch the listed steps and test result.
   Declining leaves a draft. It doesn't undo writes.
5. Look for `"status": "admitted"`. Confirm that `Synthetic canary note`
   also appears once in the app. A verified initial save alone does not
   establish admission. Keep `cache/`, `keys/` and `runs/` private. Drafts
   can contain plaintext recordings and the example uses synthetic data only.

<span id="4-change-one-input-and-inspect-the-receipt"></span>

## 4. Change one input and check the report

In the first terminal, type `reset` again. Confirm `Sample cleared.`
and check that `records` is empty. Keep the app running. In the second
terminal use the same directory and key settings.

```bash
openadapt wrap run --task task.json --param note="Review in ten days" --key-dir keys --runs-dir runs
```

The workflow runs again without starting the agent. Check for
`"path": "skill"`, `"status": "VERIFIED"`, zero model calls and
`"receipt_outcome": "VERIFIED"`. Inspect the file named by `receipt`
and refresh `/api/db`. Confirm that `Review in ten days` appears once on
`p1`.

When replay produces a report, Flow 4.2.0 writes an unsigned local
`effect-receipt.json`. Keep it private. The optional `--upload` flag posts
the file unchanged to `/api/v1/receipts`. Cloud rejects this format because
it lacks required fields such as `tool_name`. The upload result doesn't
affect the exit code. Exit code 0 proves neither acceptance nor signing.

Type `quit` in the first terminal to discard the in-memory clinic.
Local evidence and keys remain on disk.

## 5. Substitute your command

Start in a fresh directory with its own cache, keys and run history.
Replace `python agent.py` after `--` with your executable. Reusing an
admitted task can skip the command entirely. Your client must read
`OPENADAPT_TASK`, connect to `OPENADAPT_MCP_URL` with `OPENADAPT_MCP_TOKEN`
as a bearer token and use the provided tools for each browser action.
Actions taken through another browser bypass these checks.

Before changing applications, replace the origin, record identity, inputs,
expected fields, verifier and canary with values for a test tenant.
[Configure masking](../security/data-handling.md#scrubbing) and review the
agent's model connections. Keep private data out of shell arguments.

## Decide whether to retry

- On `canary_failed` or `DRAFT_NOT_ADMITTED`, inspect the test record and
  checks in `cache/inbox/`. For a missed reset, start the example again
  in a new directory with a fresh clinic. `wrap run` cannot run a draft.
- On `RECONCILIATION_REQUIRED`, keep the request ID. Reopen the record and
  reconcile any possible save before retrying. A new ID can duplicate work.
- The [Run 0 preview](run-0-preview.md#decide-whether-to-retry) also reports
  `APP_UNREACHABLE` when the app never opened and the agent never started.
