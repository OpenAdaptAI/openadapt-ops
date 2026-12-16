---
description: >-
  Wrap agents running in Browserbase, Browser Use, E2B, Daytona, or a private
  VPC and check the results of a replay in the application.
---

# Verify agents in cloud sandboxes and private VPCs

Choose a sandbox authorized for your data. The remote browser provider
can see its session. Route browser actions through OpenAdapt's MCP
tools for checks. A direct browser connection can bypass those checks.
Start with a clean environment. The wrapper filters specific credential
names, but your agent can inherit secrets exported under other names.
Treat the browser connection URL as a secret too.

Use the [released wrapper](wrap.md) with a JSON task and an agent that
calls OpenAdapt's tools. On replay, Flow 4.2.0 can write an unsigned local
effect report. Check `receipt_outcome`, inspect the file named by `receipt`
and confirm the change in the application. Exit code 0 doesn't establish
that Cloud accepted or signed a receipt.

## Browserbase (remote CDP)

Pass your Browserbase session WebSocket URL via `--cdp-url` (or leave
`BROWSERBASE_CONNECT_URL` / `OPENADAPT_CDP_URL` in the environment). OpenAdapt
passes `OPENADAPT_CDP_URL` into the wrapped command so the agent can use the same browser.

```bash
python -m pip install openadapt==1.28.0 openadapt-flow==4.2.0
BROWSERBASE_CONNECT_URL="wss://connect.browserbase.com/?apiKey=$BROWSERBASE_API_KEY&sessionId=$SESSION_ID"

openadapt wrap \
  --task task.json \
  --cdp-url "$BROWSERBASE_CONNECT_URL" \
  -- python run_browserbase_agent.py
```

If `--cdp-url` is omitted, `openadapt wrap` reads `OPENADAPT_CDP_URL` first and
falls back to `BROWSERBASE_CONNECT_URL`.

## Browser Use

Adapt the agent to use the endpoint in `OPENADAPT_MCP_URL` and the bearer
token in `OPENADAPT_MCP_TOKEN`. A script that only uses its own browser
driver won't supply the wrapper with a trace.

```bash
python -m pip install openadapt==1.28.0 openadapt-flow==4.2.0 browser-use

openadapt wrap \
  --task task.json \
  --cdp-url "$OPENADAPT_CDP_URL" \
  -- python browser_use_agent.py
```

## E2B and Daytona sandboxes

Install `openadapt` inside your E2B or Daytona container image (or at sandbox
startup). Keep the task file and the agent script in the container.

```bash
# Inside your E2B or Daytona sandbox
python -m pip install openadapt==1.28.0 openadapt-flow==4.2.0

openadapt wrap \
  --task /workspace/task.json \
  --param invoice_id=INV-1042 \
  -- python /workspace/agent.py
```

## BYOC connector (Windows, Linux, and private VPCs)

When the target application lives inside a private network, virtual desktop, or
Windows host that cloud sandboxes cannot reach, run the Bring-Your-Own-Compute
(BYOC) connector. It opens outbound HTTPS connections only; no inbound firewall
ports are required.

```bash
pip install -U openadapt
openadapt connect --token "$BYOC_CONNECTOR_TOKEN"
```

To generate a service configuration for a long-running host without echoing any
secret token, use `--print-service`:

```bash
openadapt connect --print-service windows --name clinic-runner-1
openadapt connect --print-service systemd --name vpc-runner-1
openadapt connect --print-service docker  --name vpc-runner-1
```

For workspace pairing on a personal desktop instead of a connector token, pass
`--pairing <CODE>` or `--uri <openadapt://connect...>` to `openadapt connect`.
