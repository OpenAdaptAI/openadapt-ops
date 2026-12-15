---
description: >-
  Definitions of OpenAdapt terms and the names used in commands and reports.
---

# Glossary

<span id="in-plain-words"></span>

<span id="admission"></span>**Admission**
:   A signed record that one exact version of a program passed qualification
    and may run under the Standard or Regulated profile. `qualify --certify`
    signs a local admission with a test key, which production refuses.

<span id="agent-skill"></span>**Agent Skill**
:   A `SKILL.md` file that tells an AI assistant what one workflow does, its
    inputs, and what to do after each outcome. Written by `emit-skill`. It
    holds no recorded values.

<span id="approval-mode"></span>**Approval mode**
:   Whether a run waits for an answer before each save: `each_item` (wait
    for each save), `problems_only` (only problems go to a person, after a
    readiness gate), or `not_gated` (no pause, recorded in the report).

<span id="bundle"></span>**Bundle**
:   The folder a compile writes: the program (`workflow.json`, or
    `workflow.json.enc` when encrypted), screen crops it uses to find
    targets, and a manifest with a digest of every file. The docs also call
    it the program. `openadapt flow encrypt` writes an encrypted copy.

<span id="canary"></span>**Canary**
:   A test run before wider use. In [wrap](../how-to/wrap.md), it uses
    different inputs and can save a real record. After a repair, a failed
    canary switches back to the previous version.

<span id="certify"></span>**Certify**
:   Check a program against a policy. A property of the program alone.

<span id="compile"></span>**Compile**
:   Turn one recording into a program. `induce` does the same from two or
    more recordings.

<span id="composition"></span>**Composition**
:   A parent program that runs several programs in order, each on its own
    surface, and passes confirmed values between them (`compose`).

<span id="demonstration"></span>**Demonstration**
:   One performance of the task in the real application, by a person or an
    agent, while OpenAdapt records it. A program is learned from one or more
    demonstrations.

<span id="deployment-file"></span>**Deployment file**
:   A YAML file (`deploy.yaml`) that says where the app is, where its records
    can be read, which profile and policy apply, and whether model help is
    allowed. It holds environment variable names, never secret values.

<span id="durable-run"></span>**Durable run**
:   A run that saves a checkpoint after each confirmed step and pauses when
    it stops, so it can resume without repeating a confirmed save
    (`--durable`, `resume`).

<span id="execute"></span>**Execute**
:   OpenAdapt's commercial API for submitting runs to a customer-controlled
    runner and getting back signed results.

<span id="halt"></span>**Halt**
:   A designed stop: the run refused to act because a check failed. The
    report says which check and why.

<span id="mcp"></span>**MCP**
:   Model Context Protocol. An agent uses it to call tools that OpenAdapt
    exposes, such as a browser action or an admitted workflow.

<span id="model-grounding"></span>**Model grounding**
:   Asking an AI vision model where a target is when the recorded control
    can't be found. Off by default. When on, screenshots can leave the
    computer unless the model runs on your network.

<span id="policy"></span><span id="certification-policy"></span>**Policy**
:   A set of rules a program must meet to run, such as "every save has a
    right-record check". Built in: `clinical-write` and `permissive`.

<span id="prepare"></span>**Prepare**
:   The [Cloud queue](../cloud/prepare-queue.md) where reviewers approve
    or reject a proposed action before submission.

<span id="profile"></span>**Profile**
:   The set of requirements a run is held to: `demo`, `standard`, or
    `regulated`. See [Run a workflow](../how-to/run.md#2-choose-a-profile).

<span id="qualify"></span>**Qualify**
:   Run a program against the normal case and five faults in a test copy of
    the environment where it will run, and check it saves correctly on the
    normal case and stops on every fault. A property of the program in one
    environment.

<span id="receipt"></span>**Receipt**
:   A signed report of a run. Verify it with `openadapt verify` and
    check the outcome separately. Share only the public summary. Keep
    the [private receipt](receipts.md) and supporting files local.

<span id="reconciliation"></span>**Reconciliation**
:   A person checking the record after a run ended
    `RECONCILIATION_REQUIRED`, because a save may or may not have landed.

**Record check** (effect check)
:   Compare the saved values on the intended record with the expected ones.
    `checked_how` records the method, such as reopening the record.
    See [How a save is checked](../explanation/verification.md).

<span id="recording"></span>**Recording**
:   The folder `record` writes: the steps, screenshots, and what each step
    acted on. Password fields and fields marked secret are never saved.

<span id="repair-candidate"></span>**Repair candidate**
:   A changed program proposed after a halt. It must pass review, a replay
    campaign, a fault campaign, approval by a person, and a canary before it
    becomes active.

**Right-record check** (identity check)
:   A check before an action that the screen shows the record the inputs
    name, for example the right patient's banner.

<span id="run-0"></span>**Run 0**
:   An [attended browser run in the Run 0 preview](../how-to/run-0-preview.md) that starts with a URL.
    A person approves each save. The optional YAML draft describes the
    task for review.

<span id="run-report"></span>**Run report**
:   `REPORT.md` and `report.json` in the run directory: every step, how its
    target was found, every check and its result, and the number of model
    calls.

<span id="seal"></span>**Seal**
:   The earlier name for a [receipt](#receipt). Older Seal files still
    verify with `openadapt verify`.

<span id="surface"></span>**Surface**
:   Where a program acts: a browser tab, a Windows, macOS, or Linux app
    window, or an RDP or Citrix client window. A program belongs to one
    surface.

<span id="system-of-record"></span>**System of record**
:   The app that holds the record. Flow uses the specific code
    `system_of_record` for an independent read, such as an optional
    read-only API or file export.

<span id="teach"></span>**Teach**
:   Record only the steps that fix a halt and add them to the program as a
    guarded branch for that situation (`teach`, `teach-branch`).

<span id="worklist"></span>**Worklist**
:   A CSV or JSON list where each row is one run's inputs (`for-each`,
    `run --worklist`).

The outcomes a run can end with, such as `VERIFIED` and
`RECONCILIATION_REQUIRED`, are listed in [Run outcomes](outcomes.md).
