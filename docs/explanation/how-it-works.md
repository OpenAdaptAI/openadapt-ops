---
description: >-
  How OpenAdapt turns a demonstration into a program, what happens at each
  step of a run, and what happens when something changes.
---

# How OpenAdapt works

OpenAdapt checks what an agent does in an app. It can mask private inputs
locally, hold a submission for approval and reopen the record to check the
saved values. [Wrap an agent](../how-to/wrap.md) for a task, or
[record a workflow](../how-to/record.md) to repeat it with new inputs.

<figure class="oa-diagram-frame">
<svg viewBox="0 0 980 280" role="img" aria-labelledby="oa-how-title oa-how-desc">
  <title id="oa-how-title">OpenAdapt workflow lifecycle from demonstration to verified run</title>
  <desc id="oa-how-desc">One or more demonstrations compile into a workflow bundle, pass policy certification, pass qualification against normal and fault cases, receive a signed admission, and execute deterministically. Runs end VERIFIED with a signed receipt, HALTED_BEFORE_EFFECT before writing, or RECONCILIATION_REQUIRED when a write cannot be confirmed. Halts can be taught as guarded branches back into compilation.</desc>
  <defs>
    <marker id="how-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,1 L9,5 L0,9 z" class="oa-svg-arrow-accent"/>
    </marker>
    <marker id="how-arr-v" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,1 L9,5 L0,9 z" class="oa-svg-arrow-verified"/>
    </marker>
    <marker id="how-arr-s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,1 L9,5 L0,9 z" class="oa-svg-arrow-stopped"/>
    </marker>
  </defs>

  <!-- Stage 1 -->
  <g class="oa-svg-node" data-command="openadapt flow record" data-input="A test application and a demonstration" data-outcome="Inspect the captured actions and identify inputs that vary." data-guide="../../how-to/record/">
    <rect x="12" y="34" width="128" height="92" rx="10" class="oa-svg-panel"/>
    <text x="24" y="58" font-size="10" class="oa-svg-accent">DEMONSTRATE</text>
    <text x="24" y="78" font-size="13.5" class="oa-svg-title">Show task</text>
    <text x="24" y="98" font-size="11" class="oa-svg-muted">1+ recordings</text>
    <text x="24" y="114" font-size="11" class="oa-svg-muted">person or agent</text>
  </g>
  <path d="M140,80 L164,80" class="oa-svg-line-accent oa-svg-flow" marker-end="url(#how-arr)"/>

  <!-- Stage 2 -->
  <g class="oa-svg-node" data-command="openadapt flow compile" data-input="A recording and reviewed parameters" data-outcome="Build a bundle with the steps to repeat." data-guide="../../tutorials/first-workflow/">
    <rect x="170" y="34" width="118" height="92" rx="10" class="oa-svg-panel"/>
    <text x="182" y="58" font-size="10" class="oa-svg-accent">BUILD</text>
    <text x="182" y="78" font-size="13.5" class="oa-svg-title">Compile</text>
    <text x="182" y="98" font-size="11" class="oa-svg-muted">Steps &amp; inputs</text>
    <text x="182" y="114" font-size="11" class="oa-svg-muted">+ checks</text>
  </g>
  <path d="M288,80 L312,80" class="oa-svg-line-accent oa-svg-flow" marker-end="url(#how-arr)"/>

  <!-- Stage 3 -->
  <g class="oa-svg-node" data-command="openadapt flow certify" data-input="A bundle and policy" data-outcome="Find missing checks before testing the workflow." data-guide="../../how-to/certify-and-qualify/">
    <rect x="318" y="34" width="126" height="92" rx="10" class="oa-svg-panel"/>
    <text x="330" y="58" font-size="10" class="oa-svg-accent">POLICY</text>
    <text x="330" y="78" font-size="13.5" class="oa-svg-title">Certify</text>
    <text x="330" y="98" font-size="11" class="oa-svg-muted">Policy rules</text>
    <text x="330" y="114" font-size="11" class="oa-svg-muted">&amp; coverage</text>
  </g>
  <path d="M444,80 L468,80" class="oa-svg-line-accent oa-svg-flow" marker-end="url(#how-arr)"/>

  <!-- Stage 4 -->
  <g class="oa-svg-node" data-command="openadapt flow qualify" data-input="The proposed checks and a resettable test environment" data-outcome="Run normal and fault cases to evaluate the checks." data-guide="../../how-to/certify-and-qualify/">
    <rect x="474" y="34" width="132" height="92" rx="10" class="oa-svg-panel"/>
    <text x="486" y="58" font-size="10" class="oa-svg-accent">TRIALS</text>
    <text x="486" y="78" font-size="13.5" class="oa-svg-title">Qualify</text>
    <text x="486" y="98" font-size="11" class="oa-svg-muted">Normal + 5</text>
    <text x="486" y="114" font-size="11" class="oa-svg-muted">planted faults</text>
  </g>
  <path d="M606,80 L630,80" class="oa-svg-line-accent oa-svg-flow" marker-end="url(#how-arr)"/>

  <!-- Stage 5 -->
  <g class="oa-svg-node" data-command="openadapt flow run bundle" data-input="A certified bundle, profile and exact admission" data-outcome="Apply the configured approval and record checks." data-guide="../../how-to/run/">
    <rect x="636" y="34" width="118" height="92" rx="10" class="oa-svg-panel-link"/>
    <circle cx="738" cy="50" r="4" class="oa-svg-gate-dot oa-svg-gate-dot--accent"/>
    <text x="648" y="58" font-size="10" class="oa-svg-accent">EXECUTE</text>
    <text x="648" y="78" font-size="13.5" class="oa-svg-title">Run if approved</text>
    <text x="648" y="98" font-size="11" class="oa-svg-muted">Healthy repeats</text>
    <text x="648" y="114" font-size="11" class="oa-svg-muted">Read-back check</text>
  </g>

  <!-- Branches to outcomes -->
  <path d="M754,56 L792,56" class="oa-svg-line-verified oa-svg-flow" marker-end="url(#how-arr-v)"/>
  <path d="M754,84 C774,84 772,144 792,144" class="oa-svg-line-stopped oa-svg-flow-slow" marker-end="url(#how-arr-s)"/>
  <path d="M754,108 C768,108 764,226 792,226" class="oa-svg-line-stopped oa-svg-flow-slow" marker-end="url(#how-arr-s)"/>

  <!-- Outcome 1: VERIFIED -->
  <g class="oa-svg-node" data-command="openadapt verify RUN_DIR" data-input="A signed receipt and trusted keys" data-outcome="Check who signed the report and which fields were confirmed." data-guide="../../reference/receipts/">
    <rect x="798" y="20" width="170" height="68" rx="10" class="oa-svg-panel-verified"/>
    <circle cx="952" cy="36" r="4" class="oa-svg-gate-dot oa-svg-gate-dot--verified"/>
    <text x="812" y="45" font-size="12" class="oa-svg-verified-txt">VERIFIED</text>
    <text x="812" y="64" font-size="11" class="oa-svg-muted">Report + signed receipt</text>
  </g>

  <!-- Outcome 2: HALTED_BEFORE_EFFECT -->
  <g class="oa-svg-node" data-command="openadapt flow explain RUN_DIR" data-input="Run-level transaction outcome" data-outcome="Confirm that all changes were absent or blocked before retrying." data-guide="../../reference/outcomes/">
    <rect x="798" y="106" width="170" height="72" rx="10" class="oa-svg-panel-stopped"/>
    <text x="812" y="131" font-size="10.5" class="oa-svg-stopped-txt">HALTED_BEFORE_EFFECT</text>
    <text x="812" y="150" font-size="11" class="oa-svg-muted">Stopped before save</text>
    <text x="812" y="165" font-size="11" class="oa-svg-muted">Nothing written</text>
  </g>

  <!-- Outcome 3: RECONCILIATION_REQUIRED -->
  <g class="oa-svg-node" data-command="openadapt flow explain RUN_DIR" data-input="The original request and application record" data-outcome="Reconcile possible saves with a person before retrying." data-guide="../../how-to/handle-a-halt/">
    <rect x="798" y="192" width="170" height="72" rx="10" class="oa-svg-panel-reconcile"/>
    <text x="812" y="216" font-size="9.5" class="oa-svg-reconcile-txt">RECONCILIATION_REQUIRED</text>
    <text x="812" y="235" font-size="11" class="oa-svg-muted">Save not confirmed</text>
    <text x="812" y="250" font-size="11" class="oa-svg-muted">Person checks record</text>
  </g>

  <!-- Teach loop -->
  <path d="M798,162 L229,162 L229,130" class="oa-svg-line-stopped oa-svg-flow-slow" marker-end="url(#how-arr-s)"/>
  <text x="415" y="182" font-size="11" class="oa-svg-muted">teach a guarded fix -> review -> re-qualify -> canary</text>
</svg>
<figcaption class="oa-diagram-caption">
  <span><strong>Before production</strong> build the program, check its policy and test it against both normal and faulty cases.</span>
  <span><a href="../verification/">How a save is checked &rarr;</a></span>
</figcaption>
</figure>

<span id="a-program-not-a-model-in-a-loop"></span>

## Compiled replay without a model loop

A compiled workflow stores the steps, targets and checks in a bundle.
Inspect them with `openadapt flow visualize`. A workflow that has passed its checks can run
locally without sending each step to a model.

## Three checks around every save

1. Match the identifier on screen to the record the task names.
2. Review the proposed action and values when the approval policy asks.
3. Check that the form closed without an error and the intended values
   appear. Reopen the record when necessary. The report names the
   [check method](verification.md) in `checked_how`.

If a save may have gone through, the run stops for reconciliation.
Check the record before anyone retries.

## From demonstration to production

| Stage | What it establishes |
|---|---|
| Compiled | The demonstration became a program that can be replayed. |
| Certified | The program meets a policy's rules, for example every save has a right-record check. |
| Qualified | In a test copy of the real environment, the program saved correctly on the normal case and stopped on five deliberate faults. |
| Admitted | A signed admission lets that exact program version run under the Standard or Regulated profile. |

## When the screen changes

Each step stores several ways to find its target, strongest first: the
page or window structure where the app exposes one, then image matching, then
text found by OCR, then position relative to nearby landmarks. An optional
vision model can propose a target when all of those fail, but it's off by
default and its answer still has to pass the right-record check. See
[Surfaces](surfaces.md).

When none of them finds the target, or the right-record check fails, the run
stops and writes what it saw. Someone records the fix, `teach` adds it to the
program as a guarded branch, and the repaired program goes through review,
replay and fault campaigns, approval by a person, and a canary before it
replaces the old one. See [Handle a halt](../how-to/handle-a-halt.md).

## What a run leaves behind

Flow records the steps, checks, outcome and model calls in the run report.
The signed [receipt](../reference/receipts.md) lets you verify the signer
and the reported result offline. Keep [private files](../reference/artifacts.md)
on the runner.

## Where it runs

The engine runs on a computer that can open the application, inside your
network. It can run fully offline, with an optional model server on your own
network, or connected to OpenAdapt Cloud for shared workspaces and managed
browser runs. See [Deploy](../how-to/deploy.md).
