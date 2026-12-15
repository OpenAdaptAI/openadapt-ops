---
description: >-
  Which package versions work together, the supported Python versions, and
  how versions change.
---

# Versions and compatibility

Most people install one package, `openadapt`. Its metadata picks compatible
versions of the engine and the MCP server:

```bash
python -m pip install --upgrade openadapt
openadapt version
```

## Current compatibility contract

These are the ranges the newest `openadapt` and `openadapt-flow` releases on
PyPI require. A daily check compares this table with that metadata.

| Component | Compatible range | Role |
|---|---|---|
| `openadapt` 1.x | `openadapt-flow >=4.2.0,<5.0.0` | The `openadapt` command and its `openadapt flow` commands |
| `openadapt` 1.x | `openadapt-agent >=2.3.0,<3` | The `openadapt agent` commands and the MCP server |
| `openadapt[capture]` with desktop recording | `openadapt-capture >=1.2.0,<2` | Recording on Windows, macOS, Linux, RDP, and Citrix |
| Windows control details at recording time | `openadapt-flow >=4.2.0,<5.0.0` + `openadapt-capture >=1.2.0,<2` | Keeps the UI Automation details of each clicked control for native Windows apps |
| `openadapt-flow` 4.x with the `privacy` extra | `openadapt-privacy[presidio] >=1.1.4` | Local scrubbing and redaction |
| `openadapt-flow` 4.x, including its interop, console, execute, and reward extras | `openadapt-types >=0.24.2,<0.25.0` | Shared data models, including the Execute request, status, webhook, and receipt; installed with Flow |
| Python | 3.11-3.14 | Supported runtime range |

On Intel Macs the launcher installs the engine and MCP server on Python
3.11 through 3.13. On other supported systems use 3.11 through 3.14.
Outside those ranges, `pip install openadapt` may install only the launcher.
Use `uvx --python 3.12 openadapt@latest quickstart` to select a compatible
interpreter.

## Version policy

- The launcher and engine follow semantic versioning. Breaking changes to the
  commands, the bundle format, or run contracts wait for a major release.
- 0.x schema packages such as `openadapt-types` may break at a minor
  release. Each package that uses one pins the exact minor version it tests,
  so the newest `openadapt-types` can be ahead of the range above. Install the
  range Flow names.
- Patch releases can ship at any time for security, safety, or installation
  fixes.
- Pin the exact versions a workflow was qualified on in production, and
  qualify again before an upgrade.

Release history is in the [changelog](../changelog.md).
