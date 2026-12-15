---
description: Answers to common procurement and vendor-risk questions about OpenAdapt.
---

# Procurement FAQ

This page doesn't create contract terms. The written proposal and agreement
do.

## Buying

**What does it cost?**
[Compare plans and test fees](engagements.md#run-openadapt-yourself).
The local MIT harness costs $0.

A hosted run counts toward your allowance when it reaches a recorded result, including a stop for review. Failed runs and requests refused before execution do not count.

**What does an acceptance test cover?**
Compare one implementation or two candidates with staff on the same
cases. See [scope and fees](engagements.md). There is no automatic credit
toward the first year. [Book a workflow test](https://openadapt.ai/book#test).

## License and lock-in

**What license is the software under?**
The [MIT license](../reference/packages.md#what-the-mit-license-covers)
covers the local harness, masking code and receipt verifier. Portal Packs,
customer procedures, Cloud and fleet services are commercial.

**What happens if we stop paying?**
The engine keeps running on your computers. You lose the hosted services and
support. There is no license key that turns it off.

**Can we run offline?**
Yes. The local harness can run offline when the app and any dependencies
are available locally. Hosted sign-off needs Cloud connectivity.
See [Deployment boundaries](deployment-boundaries.md).

## Security and compliance

**Do you have SOC 2?**
SOC 2 Type I readiness is underway, covering the Security and
Confidentiality criteria. As of 2026-11-20, the system description, control
mapping and security policies are drafted. We don't hold a SOC 2 report yet.
See [Security assurance](index.md#security-assurance).

**Will you sign a BAA or process patient data in your cloud?**
The managed cloud runner is for data that isn't regulated. Workflows with
patient data run inside a boundary you control. Review application and model destinations before use.
HIPAA readiness is underway, and a BAA is decided per engagement.

**Has OpenAdapt been penetration tested?**
Internal security testing is underway. The first round of testing of the
hosted service, on a staging copy, ran on 2026-11-20. An independent penetration
test is planned. To report a vulnerability, see
[Vulnerability disclosure](vulnerability-disclosure.md).

**Where does our data live?**
See [Data handling](data-handling.md).

**Who are the subprocessors?**
See [Subprocessors](subprocessors.md). A fully local deployment uses none at
run time.

**How do we audit what it did?**
A Flow workflow run writes a readable report and a machine-readable one: which record
was checked, what each record check found, any repairs, model calls, and why
it stopped. On-premises deployments add an append-only, hash-chained audit
log. See [Files and evidence](../reference/artifacts.md).

## Operation

**Does a person approve every save?**
The default `openadapt flow run` mode is `each_item`. Check the actual
[approval mode](../explanation/verification.md#how-a-save-is-approved)
in the run report. Cloud-dispatched Flow jobs use `not_gated`. Workflows
that stage actions for [Prepare](../cloud/prepare-queue.md) hold those
actions until a reviewer decides.

**What is a receipt? Is it a clinician's signature?**
A signed run receipt records the reported outcome and checks. A valid
signature can accompany a stop or an uncertain save. It doesn't grade the run. It isn't a
signature by a person, and it doesn't make OpenAdapt the legal actor. See
[Receipts](../reference/receipts.md).

**What if it gets something wrong without noticing?**
A check covers only the declared fields. Reopen the record in the app and
compare the fields your staff normally review. Use independent sessions
and staff spot-checks when evaluating a workflow.

**What are the known limits?**
See [Limits](../explanation/limits.md).

**Can another tool, such as Copilot or Power Automate, do the clicking?**
An [agent](../how-to/wrap.md) can use OpenAdapt's browser tools. If
another program submits a change itself, define a separate
[check for that write](../reference/receipts.md#check-a-write-that-something-else-made).

**What support and requalification do we get?**
The production agreement sets the support channel, response targets, what
triggers requalification (such as an application upgrade), and how evidence
is refreshed.

**Insurance, indemnity, liability?**
Set by the agreement. Ask for current certificates.
