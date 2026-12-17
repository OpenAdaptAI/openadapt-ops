---
description: >-
  Test results and source reports for browser, desktop, RDP and Citrix runs.
---

# Evidence

Each report covers the named task and environment. See
[Limits](../explanation/limits.md#validated-on) before applying a result to
your workflow.

## Duplicate submissions

In a scripted test across four applications, static CommitJIT verified
23 of 32 commits and produced no duplicates. The comparison method checked
the record and escalated without retrying. It verified 8 of 32 commits and
produced 8 duplicates. Duplicate counts alone don't measure silent errors.
[Read the experiment and its limitations in version 3 of the paper](https://arxiv.org/abs/2611.39728v3).

## Surfaces

| Surface | Kind of evidence | What was run |
|---|---|---|
| Web | Required CI and field runs | The full pipeline on every CI build, plus third-party OpenEMR and openIMIS runs on test copies with synthetic data |
| macOS desktop | Counted trials | 3 of 3 TextEdit runs with exact file contents checked; refused a case with two matching windows without changing either file |
| Windows desktop | Counted trials | 3 of 3 WinForms runs completed. OpenAdapt refused 3 of 3 stale targets and 3 of 3 ambiguous targets. |
| Linux desktop | Required CI and counted trials | A real GTK3 workflow in CI: three confirmed saves, three refusals for an ambiguous target, three for a stale one |
| RDP | Counted trials | 3 of 3 runs over a real network into Windows 11 through the Aardwolf client, with the files checked through guest tools |
| Citrix | Required CI and a stand-in | 3 normal and 3 drift runs on a Citrix stand-in with no web page structure, driven from pixels |

These reports describe specific lab setups. In your app, check the form
closed without an error and the saved values are visible. Reopen the
record when needed. See [How verification works](../explanation/verification.md).

**Windows lab.** The counted `20260717-candidate-56759c8-v2` WinForms run
completed 3/3 trials. In this test fixture an independent SQLite read confirmed 3/3 saves. The
stale-target and ambiguous-target controls each refused 3/3, with 0 silent
incorrect successes, 0 over-halts, and 0 model calls. The report also keeps
earlier diagnostic runs that were rejected; they aren't counted. It covers
the named task on a Windows 11 ARM virtual machine snapshot.
[Report](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/benchmark/windows_uia/results.json), first retained at Flow commit `defafbae758a75c8e149d9693f2cffe1f2264b8c`.

**macOS.** On one macOS 15.7.3 arm64 host, candidate `b1b61a5` completed 3/3
TextEdit trials with the exact file bytes checked, and refused a two-window
ambiguity without changing either file. The original report still reads
`status: failed`, because cleanup warnings at close were counted as a batch
failure. A separate review keeps that result, checks that the test's
processes and temporary folder were gone, and accepts the save and refusal
evidence.
[Review](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/benchmark/macos_native/textedit_counted_3plus1_b1b61a5_20260717.adjudication.json), first retained at Flow commit `ca1b522cad215875f7471782283f8f8bb8e6c998`.

**Linux.** The required CI job
[`linux-atspi-x11`](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/.github/workflows/ci.yml)
at Flow commit `3de5fc67acf3024a621f812c5a6ed9be07fac335` (Actions run
30059807758, job 89378981573) ran a fresh GTK3
process per trial on Ubuntu 24.04 with X11: 3/3 exact file saves, 3/3
ambiguous-target refusals, and 3/3 stale-target refusals, with no model
calls. It covers that test app and CI image, and doesn't establish Wayland
or arbitrary third-party application support.

**RDP.** Aardwolf 0.2.14 into a Parallels Windows 11 virtual machine
completed 3/3 file saves through the Windows Run dialog, read back through
guest tools
([report](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/benchmark/rdp/results_82a658a_20260718.sanitized.json)).
Separately, a real FreeRDP round trip recorded, compiled, and replayed a
synthetic note task: 3/3 healthy saves and 3/3 drift halts, with no model
calls
([report](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/benchmark/rdp_ladder/results.json), first retained at Flow commit
`affedc5f1f0de533a0744deaa8e30a203c91c6b3`).
That second run covers a synthetic Linux app (distinct from Aardwolf, a Windows
app, or Citrix ICA/HDX).

**Citrix.** The `--backend citrix` path binds the exact Workspace or Viewer
window and requires on-screen readiness text before a governed run. On a
stand-in with no web page structure it completed 3/3 healthy saves and 3/3
severe-drift halts with no model calls. The retained result records
`code_readiness_accepted: true` and `ica_hdx_accepted: false`: it is not a
counted real ICA/HDX batch.
[Report](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/benchmark/citrix_workspace/results.json), first retained at Flow commit
`f6faac5b900b78cbda5980de0e983a9f987285ac`.

## Fault cases

Certification and qualification run six cases, three times each, against the
exact bundle: one normal run and five where something breaks, such as a
second copy of the save button or a missing record check. Each fault case
passes only if the run stops before it can report a false success. A full
qualification of the MockMed sample on 17 October 2026 passed all 18 trials
in 71.2 seconds. See
[Certify and qualify a workflow](../how-to/certify-and-qualify.md).

## Production workflow admissions

The public list of workflow admissions is
[production-workflow-admissions.json](https://docs.openadapt.ai/production-workflow-admissions.json).
As of 14 October 2026, every entry is a synthetic workflow for remote
testing. None is a customer workflow.

## The managed runner

As of 2026-12-16, the Cloud runner's runtime manifest pins Flow 4.1.0
at release commit `02aa6887b25ce21eb5000f4f2a9c08c0018204a9`.

- Wheel SHA-256 `c1ea3374adf4ae788a36824d33e1384c359a051db690da05c825fb8c1b79e365`
- Source archive SHA-256 `d3f411f2d4794263b00554e72d228fb69ff0ea5616773d10b7e591eba5813df9`

These pins come from the source configuration in `runner/runtime-version.json`.
Check the deployed version
separately. Local runs use the version you install.

The managed runner is only for browser workflows; desktop, RDP, and Citrix
runs happen on a runner you control.
