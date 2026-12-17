# Changelog

> Release history across the OpenAdapt product repositories.


## OpenAdapt

- **[openadapt-flow-v4.3.0](https://github.com/OpenAdaptAI/OpenAdapt/releases/tag/openadapt-flow-v4.3.0)** (2026-12-17)
  Zero-file wrap, YAML tasks, MCP auto-wiring, and hash-locked pin
- **[openadapt-desktop-v0.35.6](https://github.com/OpenAdaptAI/OpenAdapt/releases/tag/openadapt-desktop-v0.35.6)** (2026-12-12)
  OpenAdapt Desktop 0.35.6: the PyPI package and the native installers.
- **[v1.28.0](https://github.com/OpenAdaptAI/OpenAdapt/releases/tag/v1.28.0)** (2026-12-08)
  The launcher installs the engine on Python 3.11, 3.12, 3.13 and 3.14.
- **[openadapt-flow-v4.2.0](https://github.com/OpenAdaptAI/OpenAdapt/releases/tag/openadapt-flow-v4.2.0)** (2026-12-08)
  Python 3.13 and 3.14
- **[openadapt-desktop-v0.35.5](https://github.com/OpenAdaptAI/OpenAdapt/releases/tag/openadapt-desktop-v0.35.5)** (2026-12-08)
  OpenAdapt Desktop 0.35.5: the PyPI package and the native installers.

## openadapt-flow

- **[v4.3.0](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/CHANGELOG.md#v430-2026-12-15)** (2026-12-15)
  `openadapt wrap --url <URL> -- <agent>` runs an agent without a hand-written task file, withholds sign-in values and inputs typed into forms with a password field, and writes a `<name>.draft.yaml` trace file when run with `--learn` or `--draft-out`.
- **[v4.2.0](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/CHANGELOG.md#v420-2026-12-08)** (2026-12-08)
  Flow installs and runs on Python 3.13 and 3.14 (`requires-python` is now `>=3.11,<3.15`). rapidocr-onnxruntime 1.4.4 stops at Python 3.12, so on 3.13 and newer the vision extra installs rapidocr 3.8.4, a later release of the same project.
- **[v4.1.0](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/CHANGELOG.md#v410-2026-11-30)** (2026-11-30)
  `openadapt wrap --person` admits a program in two questions.
- **[v4.0.1](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/CHANGELOG.md#v401-2026-11-25)** (2026-11-25)
  Native Windows qualification campaigns use the observed Windows environment and opt-in, authenticated UIA/physical fault staging.
- **[v4.0.0](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/CHANGELOG.md#v400-2026-11-24)** (2026-11-24)
  **Encryption at rest is now enabled by default** (`#2423`): recordings, compiled bundles, and run directories are written as sealed-set v3 encrypted containers unless `OPENADAPT_ENCRYPT_AT_REST=0` or `--no-encrypt` is set.

## openadapt-desktop

- **[v0.35.6](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/desktop/CHANGELOG.md#v0356-2026-12-09)** (2026-12-09)
  Updated the bundled license notices and cryptography dependency.
- **[v0.35.5](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/desktop/CHANGELOG.md#v0355-2026-12-06)** (2026-12-06)
  Simplified the Desktop interface and receipt viewer.
- **[v0.35.4](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/desktop/CHANGELOG.md#v0354-2026-11-30)** (2026-11-30)
  **desktop**: send engine events only to clients that sent the session token
- **[v0.35.3](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/desktop/CHANGELOG.md#v0353-2026-11-30)** (2026-11-30)
  **desktop**: remove the PHI mode switch from Settings; it was saved but never read, so it changed nothing
- **[v0.35.1](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/desktop/CHANGELOG.md#v0351-2026-11-29)** (2026-11-29)
  **flow**: support general on-screen read-back and graded VERIFIED floors

## openadapt-agent

- **[v2.3.0](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/agent/CHANGELOG.md#v230-2026-12-08)** (2026-12-08)
  Support Python 3.13 and 3.14 (`requires-python = ">=3.11,<3.15"`), matching `openadapt-flow` 4.2.0, which replaces `rapidocr-onnxruntime` with `rapidocr` 3.8.4 on 3.13 and newer.
- **[v2.2.4](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/agent/CHANGELOG.md#v224-2026-11-24)** (2026-11-24)
  Accept `openadapt-flow` 4.x (`openadapt-flow[vision]>=2.2.0,<5` and `tutorial` extra `openadapt-flow[browser,macos,vision]>=2.2.0,<5`) so `openadapt 1.24.0` can resolve with `openadapt-flow 4.0.0` (now live on PyPI).
- **[v2.2.3](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/agent/CHANGELOG.md#v223-2026-11-22)** (2026-11-22)
  Restore Official MCP Registry (`registry.modelcontextprotocol.io`) auto-syndication from the monorepo `release-package.yml` workflow via GitHub OIDC (`mcp-publisher`) for packages shipping `server.json`.
- **[v2.2.2](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/agent/CHANGELOG.md#v222-2026-11-14)** (2026-11-14)
  Accept `openadapt-flow` 3.x.
- **[v2.2.1](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/agent/CHANGELOG.md#v221-2026-10-18)** (2026-10-18)
  First release from the [OpenAdapt monorepo](https://github.com/OpenAdaptAI/OpenAdapt) (`packages/agent`).

## openadapt-ml

- **[v0.17.0](https://github.com/OpenAdaptAI/openadapt-ml/releases/tag/v0.17.0)** (2026-10-17)
  Ignore every .env variant, not one at a time
- **[v0.16.3](https://github.com/OpenAdaptAI/openadapt-ml/releases/tag/v0.16.3)** (2026-07-28)
  Preserve benchmark agent failures
- **[v0.16.2](https://github.com/OpenAdaptAI/openadapt-ml/releases/tag/v0.16.2)** (2026-07-28)
  Stop reporting evaluation and grounding failures as empty results
- **[v0.16.1](https://github.com/OpenAdaptAI/openadapt-ml/releases/tag/v0.16.1)** (2026-06-12)
  Repair 8 latent import/kwarg bugs; add import-integrity and packaging guards
- **[v0.16.0](https://github.com/OpenAdaptAI/openadapt-ml/releases/tag/v0.16.0)** (2026-06-12)
  Align GRPO prompt format with SFT training format

## openadapt-evals

- **[v0.98.0](https://github.com/OpenAdaptAI/openadapt-evals/releases/tag/v0.98.0)** (2026-10-17)
  fix: stale evidence notice, fresh-clone installs, RL instruction
- **[v0.97.1](https://github.com/OpenAdaptAI/openadapt-evals/releases/tag/v0.97.1)** (2026-09-03)
  chore(prime): pin the environment to the release that carries wrong_record
- **[v0.97.0](https://github.com/OpenAdaptAI/openadapt-evals/releases/tag/v0.97.0)** (2026-09-03)
  docs(prime): install the environment from the Prime Intellect hub
- **[v0.96.1](https://github.com/OpenAdaptAI/openadapt-evals/releases/tag/v0.96.1)** (2026-09-02)
  fix(prime): pin verifiers below 0.3.2, the last release with SingleTurnEnv
- **[v0.96.0](https://github.com/OpenAdaptAI/openadapt-evals/releases/tag/v0.96.0)** (2026-09-01)
  feat(prime): openadapt-mockmed-extradup verifiers environment

## openadapt-capture

- **[v1.4.0](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/capture/CHANGELOG.md#v140-2026-11-19)** (2026-11-19)
  A plain `pip install openadapt-capture` no longer installs Matplotlib, sounddevice, soundfile or Pympler, and alembic is removed.
- **[v1.3.0](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/capture/CHANGELOG.md#v130-2026-10-17)** (2026-10-17)
  **shadow**: Add shadow mode, an opt-in, local detector of repeated work.
- **[v1.2.2](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/capture/CHANGELOG.md#v122-2026-07-28)** (2026-07-28)
  Stop fabricating display metrics, window data, and UIA evidence
- **[v1.2.1](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/capture/CHANGELOG.md#v121-2026-07-27)** (2026-07-27)
  Narration stays on the device. Recording stops if local capture is unavailable.
- **[v1.2.0](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/capture/CHANGELOG.md#v120-2026-07-26)** (2026-07-26)
  Bound native structural evidence

## openadapt-privacy

- **[v1.1.4](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/privacy/CHANGELOG.md#v114-2026-11-21)** (2026-11-21)
  **presidio**: `PresidioScrubbingProvider.sanitization_config()` reports the non-secret effective policy digest and the local Presidio, spaCy, Pillow and spaCy model versions, and `sanitization_operation()` holds one immutable policy for a whole outbound scan. openadapt-flow 3.4.0 binds sanitized reuse and approval to this identity and needs this release.
- **[v1.1.3](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/privacy/CHANGELOG.md#v113-2026-10-18)** (2026-10-18)
  **scan**: Drop site-specific tokens from the forbidden-path list
- **[v1.1.2](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/privacy/CHANGELOG.md#v112-2026-10-14)** (2026-10-14)
  Correct the fill colour docs and give the scan CLI real help text (openadapt-privacy#23)
- **[v1.1.1](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/privacy/CHANGELOG.md#v111-2026-10-14)** (2026-10-14)
  The PHI scanner stops on errors and no longer requires pip.
- **[v1.1.0](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/privacy/CHANGELOG.md#v110-2026-09-01)** (2026-09-01)
  Add stdlib git/CI PHI scanner (openadapt-privacy#20)

## openadapt-types

- **[v0.24.3](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/types/CHANGELOG.md#v0243-2026-12-01)** (2026-12-01)
  Compatibility: for every input 0.24.2 accepts, `outcome_word` and `build_evidence_scope` return the same word except for a confirmed level 1 or level 2 check with no basis.
- **[v0.24.2](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/types/CHANGELOG.md#v0242-2026-11-23)** (2026-11-23)
  0.24.1 was stamped on main but never published.
- **[v0.24.0](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/types/CHANGELOG.md#v0240-2026-10-20)** (2026-10-20)
  The models live in this package again, and it depends only on `pydantic>=2.5`; the Python 3.13 cap is gone.
- **[v0.23.0](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/types/CHANGELOG.md#v0230-2026-10-18)** (2026-10-18)
  First release from the [OpenAdapt monorepo](https://github.com/OpenAdaptAI/OpenAdapt) (`packages/types`).
- **[v0.22.0](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/types/CHANGELOG.md#v0220-2026-10-17)** (2026-10-17)
  **readme**: A person or an agent shows the task; drop 'once'

## openadapt-grounding

- **[v0.1.2](https://github.com/OpenAdaptAI/openadapt-grounding/releases/tag/v0.1.2)** (2026-01-29)
  Use filename-based GitHub Actions badge URL
- **[v0.1.1](https://github.com/OpenAdaptAI/openadapt-grounding/releases/tag/v0.1.1)** (2026-01-29)
  **ci**: Remove build_command from semantic-release config
- **[v0.1.0](https://github.com/OpenAdaptAI/openadapt-grounding/releases/tag/v0.1.0)** (2026-01-17)

## openadapt-retrieval

- **[v0.1.2](https://github.com/OpenAdaptAI/openadapt-retrieval/releases/tag/v0.1.2)** (2026-01-29)
  Use filename-based GitHub Actions badge URL
- **[v0.1.1](https://github.com/OpenAdaptAI/openadapt-retrieval/releases/tag/v0.1.1)** (2026-01-29)
  **ci**: Remove build_command from semantic-release config
- **[v0.1.0](https://github.com/OpenAdaptAI/openadapt-retrieval/releases/tag/v0.1.0)** (2026-01-17)
