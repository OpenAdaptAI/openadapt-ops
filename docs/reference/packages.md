---
description: >-
  Every OpenAdapt package, what it is for, where its source lives, and
  whether you need it.
---

# Packages

For the quickstart, use `pip install openadapt`. It installs the engine
and the MCP server. The [kernel guide](../guides/openadapt-kernel.md)
uses a separate installation.

OpenAdapt maintains its product packages in one monorepo,
[OpenAdapt](https://github.com/OpenAdaptAI/OpenAdapt), under `packages/`.
File issues and pull requests there.

| Package | What it is | Source | Do you need it? |
|---|---|---|---|
| `openadapt` | The `openadapt` command: `quickstart`, `setup`, `wrap`, `verify`, `receipt`, `doctor`, `deploy`, `connect`, and the `flow` and `agent` command groups | [OpenAdapt](https://github.com/OpenAdaptAI/OpenAdapt) | Yes. Start here. |
| `openadapt-flow` | The engine: recording, compiling, checks, qualification, runs, repair | [`packages/flow`](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/packages/flow) | Installed by `openadapt` |
| `openadapt-agent` | The MCP server and Agent Skills for AI agents | [`packages/agent`](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/packages/agent) | Installed by `openadapt` |
| `openadapt-types` | Shared data models: screen state, actions, Execute contracts | [`packages/types`](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/packages/types) | Installed by `openadapt-flow` |
| `openadapt-capture` | The desktop recorder | [`packages/capture`](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/packages/capture) | For recording desktop apps: `openadapt[capture]` |
| `openadapt-privacy` | Scrubbing and redaction of identifiers in text and images | [`packages/privacy`](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/packages/privacy) | For scrubbing: `openadapt[privacy]` |
| `openadapt-kernel` | Build and check form instructions from Chrome recordings | [`packages/kernel`](https://github.com/OpenAdaptAI/OpenAdapt/tree/openadapt-kernel-v0.2.0/packages/kernel) | For browser drafts, use the [standalone kernel](#standalone-kernel). |
| `openadapt-parity` | Compare old and new system outputs before a cutover | [`packages/parity`](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/packages/parity) | For a system migration; follow the [cutover guide](../guides/parity.md) to install from source. |
| `openadapt-desktop` | The OpenAdapt Desktop app | [`packages/desktop`](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/packages/desktop) | For the desktop app; installers at [openadapt.ai/download](https://openadapt.ai/download) |

## What the MIT license covers

The [MIT harness](https://github.com/OpenAdaptAI/OpenAdapt) includes
`openadapt.wrap(agent)`, the `openadapt wrap` CLI, local masking,
single-machine control and the [seal-view receipt verifier](receipts.md).
The public benchmark tools are available separately.

[OpenAdapt Cloud](https://app.openadapt.ai) provides paid shared Prepare
sign-off, role-based access, SSO and audit retention. Commercial offerings
also include Portal Packs for specific applications, customer procedures,
fleet management and enterprise deployment support. A business associate
agreement (BAA) requires a separate [deployment review](../security/index.md).
Installing the MIT packages doesn't include these services or agreements.

## How the engine packages fit together

The launcher installs Flow and the agent CLI on
[supported Python versions](compatibility.md). Flow depends on
`openadapt-types` for shared contracts. Use the compatible versions the
installer selects.

## Research

Recording, compiling, and running a workflow don't use these. They stay in
their own repositories:

| Package | What it is | Source |
|---|---|---|
| `openadapt-evals` | Benchmark harnesses for GUI agents | [openadapt-evals](https://github.com/OpenAdaptAI/openadapt-evals) |
| `openadapt-ml` | Model training and inference for GUI automation agents | [openadapt-ml](https://github.com/OpenAdaptAI/openadapt-ml) |
| `openadapt-viewer` | HTML viewers for training dashboards and benchmark results | [openadapt-viewer](https://github.com/OpenAdaptAI/openadapt-viewer) |

## Standalone kernel

OpenAdapt 1.28.0's kernel extra selects a version below 0.2. Install
the browser tools in a fresh environment for the [kernel guide](../guides/openadapt-kernel.md).

```bash
python -m pip install 'openadapt-kernel[browser]==0.2.0'
openadapt-kernel --help
```

## Extras of `openadapt`

For a surface, combine `capture` with that surface, for example
`"openadapt[capture,windows]"`. The surface extras are `[browser]`,
`[windows]`, `[macos]`, `[linux]`, and `[rdp]`. The others are `[capture]`,
`[privacy]`, `[flow]`, `[agent]`, `[core]`, `[all]`, `[dev]`, and the
research extras `[ml]`, `[evals]`, `[viewer]`, `[grounding]`, and
`[retrieval]`.
