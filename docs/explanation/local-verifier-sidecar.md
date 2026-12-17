---
description: >-
  Decide when to add an optional local screen verifier and how to keep its data on your network.
---

# Local verifier sidecar

An agent can call OpenAdapt through [MCP](../how-to/connect-an-agent.md)
or work through [wrap](../how-to/wrap.md). Neither path needs access to
the agent's model weights. For a workflow that needs a visual check, a
separate process on your hardware can inspect the screen.

## Architecture boundary

| Component | Responsibility |
|---|---|
| Agent | Propose the next action. Review what its provider receives. |
| Local runner | Check the record, enforce approvals and read back the saved values. |
| Optional verifier | Compare screen evidence against the configured check and return a decision. |

Use the app's own controls to check the saved record where possible.
A visual check can help when a remote session exposes only pixels.
It doesn't replace [required approvals](verification.md#how-a-save-is-approved).

## Serve the verifier on your network

Flow's [sidecar server](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/openadapt_flow/byoc_veto_server.py)
accepts verification requests at `POST /v1/verify` and exposes
`GET /healthz`. It requires a configured model backend. The
[adapter registry](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/flow/openadapt_flow/multi_lora_veto.py)
maps applications to adapters. Check the license and hardware requirements
of each model you deploy.

1. Put the service on a host authorized to process the screen data.
   Keep access local or inside your private network.
2. Configure tenant credentials, allowed applications and single-use
   run bindings. Keep credentials outside recordings and command arguments.
3. Check the health endpoint on the configured host and port. For example,
   for a local instance on port 8443, use `curl http://127.0.0.1:8443/healthz`.
4. Test the full workflow with synthetic records. Treat `HALT_ESCALATE`
   as a request for review. If a save may have happened, check the
   [run outcome](../reference/outcomes.md) before retrying.

For a connected runner, review [deployment boundaries](../security/deployment-boundaries.md)
and [data handling](../security/data-handling.md).
