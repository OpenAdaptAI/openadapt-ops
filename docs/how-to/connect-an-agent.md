---
description: >-
  Give an AI agent your compiled workflows as tools over MCP, read the four
  outcomes, and write an Agent Skill for one workflow.
---

# Connect an agent

Use the Model Context Protocol (MCP) server when you have a workflow
and want the agent to supply inputs and receive an outcome. The local
server exposes each workflow as a tool. By default, it keeps recordings
and screenshots out of the response.

To let an agent drive the browser through OpenAdapt for one task, see
[Wrap an agent](wrap.md). That path starts its own endpoint for each
command. It needs no persistent client registration.

## Developer and integration map

<figure class="oa-diagram-frame oa-map" aria-label="Four routes for an agent">
<div class="oa-choices">
<a class="oa-stage" href="../wrap/" data-command="openadapt wrap --task task.json -- COMMAND" data-input="JSON task, verifier, canary inputs and an MCP client" data-outcome="The agent uses a per-run endpoint. Only actions through its tools are checked."><strong>Wrap an agent</strong><small>Agent → browser tools</small></a>
<a class="oa-stage" href="#try-the-sandbox" data-command="openadapt agent serve --sandbox-engine simulated" data-input="A workflow name, request ID and inputs" data-outcome="This command forces simulation. Check proof before interpreting the outcome."><strong>Call a workflow</strong><small>MCP client → program</small></a>
<a class="oa-stage" href="#wrap-a-python-tool" data-command="openadapt.wrap(...)" data-input="A Python callable, expected change, read-back and identity constraints" data-outcome="Check the result of a tool you control. Configure trust before relying on signed results."><strong>Wrap a Python tool</strong><small>Callable → checked result</small></a>
<a class="oa-stage" href="../../reference/receipts/#check-a-write-that-something-else-made" data-command="openadapt flow verify-run" data-input="Write record, expected fields and baseline from before the write" data-outcome="Read the configured record source after the external action. This cannot block the original click."><strong>Check an external write</strong><small>App → verifier</small></a>
</div>
<figcaption class="oa-diagram-caption">Choose by who controls the action. The first two routes drive a browser or a program. The other routes check a change made by your code.</figcaption>
</figure>

Use `openadapt setup --dry-run` to preview client settings. To run your
own workflow, [serve a bundle](#serve-your-own-workflows) or
[package it for a client](../reference/cli.md#agents). For a remote
browser, see [Cloud sandboxes and private VPCs](verify-cloud-sandboxes.md).

## Try the sandbox

The default `--sandbox-engine auto` uses Flow when available and simulates
otherwise. Choose an engine explicitly to test the client or
[run MockMed locally](#run-mockmed-locally).

To test the `add_triage_note` workflow without opening any application,
register the simulated server in Claude Code.

```bash
claude mcp add --scope user openadapt -- uvx --python 3.12 --from openadapt-agent==2.3.0 openadapt-agent serve --sandbox-engine simulated
```

Claude Code starts the server the next time you run `claude`.
`--scope user` makes it available in every folder.

1. Run `claude`.
2. Optional: type `/mcp` to check that `openadapt` is connected.
3. Ask: "Use the OpenAdapt sandbox to run add_triage_note with the note
   'Synthetic: recheck blood pressure in 2 weeks' and request id demo-0001."

The agent calls `list_workflows`, then `run_workflow`. The result includes:

```json
{
  "outcome": "done",
  "label": "Done and checked",
  "safe_to_retry": false,
  "next_step": "none",
  "proof": "simulated",
  "model_calls": 0,
  "what_happened": "Simulated sandbox result (no app was opened): Saved the change and read the record back to confirm it."
}
```

This `done` result is simulated. No note was saved.

Add `sandbox_case` to the inputs to see each outcome. The tool's input
schema lists every case, among them `normal`, `duplicate_record`,
`timeout_after_save`, and `app_offline`. Use a new request id for each try. A used id returns the
earlier result, or `did_not_run` with `request_id_conflict` if the inputs
changed.

### Run MockMed locally

To drive the synthetic clinic in a hidden browser, replace the simulated
server and restart `claude`. Use a fresh request ID. The `flow` setting requires
the engine to be installed. If MockMed fails to start, Flow 4.2.0 can
still switch to simulation. Check `proof` on every result.

```bash
claude mcp remove --scope user openadapt
claude mcp add --scope user openadapt -- uvx --python 3.12 --from 'openadapt-agent[tutorial]==2.3.0' openadapt-agent serve --sandbox-engine flow
```

The first run records the workflow. If it returns `running`, call
`get_run`. Look for `"proof": "local"` and `"outcome": "done"` to confirm
a save in MockMed.

For any client that reads an `mcpServers` file, such as Claude Desktop or
Cursor:

```json
{
  "mcpServers": {
    "openadapt": {
      "command": "uvx",
      "args": [
        "--python", "3.12",
        "--from", "openadapt-agent[tutorial]==2.3.0",
        "openadapt-agent", "serve",
        "--sandbox-engine", "flow"
      ]
    }
  }
}
```

## Wrap a Python tool

With the [released CLI environment](wrap.md#1-install-the-released-cli)
active, run this in Python. It writes only to a temporary directory. The
caller pins the record ID before the call and reads the file again afterward.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import openadapt

with TemporaryDirectory() as folder:
    record = Path(folder) / "P1.txt"

    def save(patient, note):
        (Path(folder) / f"{patient}.txt").write_text(note, encoding="utf8")

    checked_save = openadapt.wrap(
        save,
        pinned={"patient": "P1"},
        check=lambda result: record.read_text(encoding="utf8") == "Follow-up",
        signing_key=False,
    )
    checked_save(patient="P1", note="Follow-up")
    receipt = checked_save.last_receipt
    print(receipt.outcome, receipt.checked_how, receipt.signed)
```

`caller_check` means OpenAdapt ran your check. It cannot establish what
your function actually read. This example explicitly disables signing.
For a signed receipt, omit `signing_key=False` and provision a trusted
signing key first. Without a key the SDK can return a digest alone.
See the [Python wrapper](https://github.com/OpenAdaptAI/OpenAdapt/blob/openadapt-flow-v4.2.0/openadapt/wrap_sdk.py)
and [receipt trust](../reference/receipts.md#who-signed-it).

## Serve your own workflows

```bash
openadapt agent serve --mode production --bundles /srv/openadapt/bundles \
  --runs-dir /var/lib/openadapt/runs --config deploy.yaml
```

| Mode | What the agent gets |
|---|---|
| No `--mode`, with `--bundles` | Your workflows, listed but not runnable, plus read-only tools for past runs |
| `--mode production` | Runs of your workflows |
| `--mode attended` | Runs, plus decisions on stopped runs by a person at this computer |

Each run goes through `openadapt flow run`, so every gate in
[Run a workflow](run.md) applies. A workflow that isn't ready returns
`did_not_run` with `not_ready_to_run`, and `failed_checks` names what's
missing, such as `not_certified`. Expect that the first time you serve a new
recording.

The agent can't change `--url`, `--config`, `--policy`, `--timeout`, or
`--approval-mode`. Give every server for the same work the same absolute
`--runs-dir`: the check that stops a second entry covers one runs folder.

## The four outcomes

Check `proof` first. If it is `simulated`, no application opened. Report a
simulation even when `outcome` is `done`. A local MockMed run changes only
the synthetic clinic.

| `outcome` | What happened | What the agent does next |
|---|---|---|
| `done` | On a real run, the record check confirmed the save | Report completion only for the application that ran. Don't send it again. |
| `needs_review` | Stopped before a save, waiting for a decision. Nothing was written, unless `record_changed` is `unknown`. | Don't start the work again. Call `get_run` later. |
| `not_sure_if_saved` | A save may have gone through, but it wasn't confirmed | Never retry. A person checks the record. |
| `did_not_run` | This call wrote nothing | If `safe_to_retry` is true, fix the cause and resend the same request. |

Never summarize a halt as success
when you report back to a person. While a run is still going, `outcome` is
`running`; call `get_run` until it changes. Branch on `outcome` and `safe_to_retry`. `next_step` is a fixed
code: `none`, `call_get_run`, `wait_for_person`, `check_record`,
`fix_inputs`, `fix_setup`, or `retry`. The mapping from engine outcomes is in
[Run outcomes](../reference/outcomes.md#what-an-agent-sees).

Every `run_workflow` call carries your own `request_id`. Sending the same
request again never enters the values twice; it returns the earlier result.

## Approvals

Each save waits for approval unless the operator starts the server with
another `--approval-mode`. While it waits, the agent gets `needs_review` with
the reason `waiting_for_approval`. `get_approval_mode` tells the agent which
mode applies and whether it may answer; no tool changes the mode.

By default a person answers, on the computer that runs OpenAdapt; see
[Run a workflow](run.md#answer-a-waiting-save). To let your agent answer,
start the server with `--delegate-approvals AGENT_ID`, an opaque id such as
`agent:intake-bot`. The agent then gets two more tools:

- `list_approval_requests` lists a run's waiting saves: each `request_id`,
  `request_sha256`, step, step class, and expiry, without values or
  screenshots.
- `answer_approval_request` approves or declines one of them.

Flow accepts the agent's answer only where the run's approver policy allows
an agent for that step class, and records the agent as the approver. Without
a policy, or for a clinical write without the customer's opt-in, the answer
is refused and a person answers. See
[Let an agent or system answer](run.md#let-an-agent-or-system-answer).

## Tools

Which tools the agent gets depends on how the server starts.

| Tool | What it does | Offered when |
|---|---|---|
| `list_workflows` | Lists each workflow's name, purpose, what done means, and inputs | Always |
| `run_workflow` | Runs a workflow with your inputs and `request_id`, waiting up to `wait_seconds` | The sandbox, `--mode production`, or `--mode attended` |
| `get_run` | Gets a run's result, waiting up to `wait_seconds` while it runs | Always |
| `get_approval_mode` | Reports the approval mode and whether the agent may answer | `--mode production` or `attended` |
| `list_approval_requests`, `answer_approval_request` | List and answer waiting saves | Also `--delegate-approvals` |
| `get_repair_screen`, `teach_repair` | Get the screen where a run stopped, and show the one click past it | Also `--repair-access`; see [Handle a halt](handle-a-halt.md) |
| `get_workflow` | One workflow's structure and certification result, without recorded values | `--bundles` |
| `get_run_report` | A count-only summary of a stored run; `get_run` is preferred | `--bundles` |
| `list_needs_attention`, `get_attention_item` | Stopped runs and the decisions allowed on each; reload one before deciding | `--bundles` |
| `reject_attention`, `teach_attention`, `escalate_attention` | End a stopped run, ask for a corrective demonstration, or keep it paused for a colleague | `--mode attended` |
| `continue_attention`, `skip_attention` | After a person finishes the step in the app, check it and resume; or take a skip path the workflow declares | `--mode attended` with `--config` |
| `run_<workflow>` | One older run tool per workflow. It takes no `request_id`, so a retry can enter the values twice. Use `run_workflow`. | `--mode production` or `attended` |

`serve --authoring` offers a separate set for recording with an agent; see
[Record a demonstration](record.md#an-agent-records):

| Tool | What it does |
|---|---|
| `observe` | Returns the pinned window's structure, without screenshots, text values, titles, or URLs |
| `start_record` | Starts a recording on the pinned browser, window, or remote session |
| `click` | Clicks one observed node, or `x`,`y` pixels |
| `type` | Types text the agent chose. Not for secrets or for what a person types. |
| `pause_for_input` | Pauses so a person types in the app, such as a sign-in. The agent never sees the value. |
| `continue_input` | Ends the pause. In Desktop, its overlay's **Continue** does this. |
| `halt`, `stop_record` | Stop the session without compiling |
| `compile` | Compiles the recording into a draft bundle |
| `admit` | Asks the person to accept the draft in a form the client shows. No agent argument accepts it. |
| `get_command_result` | Returns the last authoring result |
| `set_coach`, `get_coach` | Set and read a short hint shown to the person |
| `bind_status` | Reports the local session's status |

## Server options

`openadapt agent serve --help` lists every flag; the
[command help](../reference/cli-help.md#openadapt-agent-serve) has the full
text. The agent can't change any of them.

| Flag | What it does |
|---|---|
| `--mode sandbox`, `production`, or `attended` | What the agent gets; see [Serve your own workflows](#serve-your-own-workflows). `sandbox` is the default without `--bundles`. |
| `--bundles DIR` | One bundle, or a folder of bundles |
| `--url URL`, `--config YAML`, `--policy NAME-OR-PATH` | The app, the deployment file, and the policy passed to every run |
| `--runs-dir DIR` | Where runs and evidence go (default `OPENADAPT_AGENT_RUNS_DIR`, else `~/.openadapt/runs`) |
| `--timeout SECONDS` | How long one run may work (default 600). Time waiting for an approval doesn't count. |
| `--approval-mode MODE` | The approval mode for every run; see [Approvals](#approvals) |
| `--delegate-approvals AGENT_ID` | Lets the agent answer waiting saves where the approver policy allows |
| `--repair-access FILE`, `--repair-dir DIR`, `--hold-on-halt SECONDS` | Screen access for repairs, where repair records live, and how long a halted browser page stays open (default 300) |
| `--allow-attended-actions` | Part of `--mode attended`: the decision tools for stopped runs |
| `--headed` | Shows the browser; a person needs it to continue or skip a stopped web run |
| `--authoring` | The recording tools above. `--url` with `--headed` opens a new browser with no saved sign-ins. |
| `--windows-agent-url URL` | With `--authoring`: record a native Windows app through the Windows agent server. The token comes from `OAFLOW_AGENT_TOKEN`. |
| `--remote-window APP`, `--citrix`, `--remote-window-title TITLE` | With `--authoring`: record in an RDP or Citrix client window, from pixels |
| `--authoring-screens off`, `scrubbed`, or `unscrubbed` | With `--authoring`: whether the agent may see the pinned window. `scrubbed` removes identifiers first and shares nothing if that fails. Default `off`. |
| `--sandbox-engine auto`, `flow`, or `simulated` | The default `auto` selects `flow` when available and `simulated` otherwise. |
| `--allow-protected-export` | Sends recorded values, reports, and output to the agent. See [Security](#security). |
| `--allow-model-grounding` | Allows a configured model grounder; screenshots can leave the computer |
| `--allow-url-override` | Lets callers pass a `url` per call |
| `--allow-synthetic-recorded-defaults` | Demo only: omitted inputs reuse recorded values |
| `--flow-cli CMD`, `--extra-run-arg ARG` | Change how Flow is called. Either can relax Flow's checks. |

`--allow-run` is an older name for `--mode production`, or `--mode sandbox`
without `--bundles`. `--tutorial` is an older name for `--mode sandbox`.

## Write an Agent Skill

```bash
openadapt agent emit-skill bundle --out ~/.claude/skills
```

This writes a `SKILL.md` for one workflow: what it does, its inputs, how to
call it, and what to do after each outcome. It holds no recorded values or
secrets. `--include-bundle` also copies the bundle, which can hold recorded
values, so keep that copy as private as the recording.

## Security

- The server talks only over stdio and has no sign-in. Don't expose it over
  a network.
- By default the agent gets cards, fixed sentences, ids, and counts.
  `--allow-protected-export` sends recorded values, reports, and output to
  the agent; use it only where the agent's model may see that data.
- Run folders hold the values entered and screenshots of each step. Treat
  them as protected data.
- Model grounding is off unless the deployment file or
  `--allow-model-grounding` turns it on. When it's on, screenshots can leave
  the computer.

## Agents in ChatGPT or Claude on the web

A web chat can't start a server on your computer. To record from one:

1. Open [Create a workflow brief](https://openadapt.ai/#job-box), describe
   the job and create the brief.
2. On the job page, click **Connect this computer**. Its **Open OpenAdapt**
   link is the runner link (`openadapt://runner?pack=...&bind=oab_...`). It
   opens OpenAdapt Desktop if you have it. The link works once and expires
   after five minutes if nobody claims it.
3. Without Desktop, copy that link and run this on the computer that has the
   app:

    ```bash
    openadapt agent authoring connect '<runner link>'
    ```

It polls openadapt.ai over outgoing HTTPS and asks you in the terminal before
a chat account may drive it.
