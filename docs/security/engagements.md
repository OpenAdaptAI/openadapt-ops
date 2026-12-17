---
description: Compare automation with staff on the same cases and agree on acceptance criteria before testing.
---

# Independent acceptance tests

Choose one workflow and compare staff with one or two automation candidates
on the same cases. The fee is **$5,000 for one candidate** over two weeks or
**$10,000 for two candidates** over four weeks. Timing starts when access
is ready. Confirm the scope and terms in your written proposal.

[Book a workflow test](https://openadapt.ai/book){ .md-button .md-button--primary }
[See a sample acceptance report](#sample-acceptance-report){ .md-button }

[Try the sample review queue](https://app.openadapt.ai/prepare?demo=1)

## Run OpenAdapt yourself

| Plan | Price and scope |
|---|---|
| Local (MIT Open Source) | **$0** for unlimited local workflows on your machine or infrastructure. Includes local masking and MCP. A workflow that passes its checks can repeat locally without model calls. |
| Cloud Self-Serve | Non-regulated test data only. Free stops at 100 hosted runs/month. With an active pay-as-you-go subscription, the first 100 runs each month are free, then **$0.05/run**. |
| Builder | **$79/month** for 2,000 hosted runs/month, then **$0.04/run**. |
| Dedicated Runner | **$499/month** per runner. |

A hosted run counts toward your allowance when it reaches a recorded result, including a stop for review. Failed runs and requests refused before execution do not count.

See [how many runs can start at once](../cloud/hosted-runs.md).

## Work with OpenAdapt

- **Independent Acceptance Test** compares one or two candidates with staff
  on your workload. Measure accuracy and staff review share, and retain
  signed receipts. The fixed fees above apply regardless of the decision.
- **Managed Production & Oversight** costs **$2,000-$4,000/month** for
  local or VPC deployment, team Prepare sign-off and 48-hour workflow
  repair when portals change. A BAA is available by agreement after review.
  [Discuss managed production](https://openadapt.ai/book).

## What you provide

- A staff operator, a decision owner and a test environment you're
  authorized to use. Confirm access, sign-in and reset procedures.
- Representative cases and the fields a reviewer should compare.
  Use synthetic or de-identified data where possible. Agree on
  [deployment boundaries](deployment-boundaries.md) before testing.
- The version of each candidate, required approvals and the maximum
  share of cases staff can review. Keep mandatory reviews in the count.

## How acceptance is judged

Count every case, including stops and unfinished work. Have an independent
session reopen each record in the app. Compare the identifier, required
fields and number of entries. A person spot-checks the results.

Report completion, incorrect entries, duplicate submissions, review time
and the share of cases needing staff. Compare the results with the
thresholds agreed before the first run. Keep any uncertain submission
on hold until staff have checked it.

## No-go criteria

Stop if the team cannot confirm required values, meet approval rules or
stay within the agreed review limit. Document the cases that need staff
judgment and any conditions that would require a new test.

## What you receive

The report records the cases, candidate versions, results and the decision
for the tested environment. A separate [qualification and admission](../how-to/certify-and-qualify.md)
is required to run a compiled workflow in production.

### Sample acceptance report

This example illustrates the decision format with synthetic cases.

| Case | Staff comparison | Decision |
|---|---|---|
| Crown claim | Both selected the dependent's date of birth and the agreed payee. The reopened record matched. | Accept this case and retain the signed receipt. |
| Missing carrier response | Staff found an existing submission in the portal. The candidate stopped after sending. | Hold for review. Reconcile the existing submission before releasing the case. |

**Decision for this example** · With a requirement for confirmation on
every case without intervention, the second case blocks deployment.
Keep staff review in place and retest after the carrier check changes.

## Limits of the test

The test grants no permission to change production data and provides no
compliance certification. A BAA, deployment support and any fee credit
require a written agreement. See [Security and procurement](index.md).

[Book a workflow test](https://openadapt.ai/book){ .md-button .md-button--primary }
