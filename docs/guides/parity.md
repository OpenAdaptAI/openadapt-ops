---
description: >-
  Compare the outputs of an old and a new system before you switch, and list
  every rule that was never compared.
---

# Compare systems before a cutover

Use `openadapt-parity` when you replace an old system and need to show that
the new one produces the same results. It has three commands:

| Command | What it does |
|---|---|
| `link` | Groups work events from several roles into one case per policy, order, claim or other unit of work. |
| `graph` | Finds the repeated workflows, estimates the work in each step and writes the result in open formats. |
| `compare` | Compares old and new outputs record by record, then approves or blocks cutover. |

The package uses the MIT license. It has no other runtime dependencies and
makes no network requests.

## Install

Use Python 3.10 or newer. The package isn't on PyPI, so install it from the
[OpenAdapt repository](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/packages/parity):

```bash
python -m pip install 'openadapt-parity @ git+https://github.com/OpenAdaptAI/OpenAdapt#subdirectory=packages/parity'
openadapt-parity --help
```

The examples on this page use `openadapt-parity`. The `openadapt` launcher in
the repository also accepts `openadapt parity` with the same arguments, once
this package is installed beside it. OpenAdapt 1.28.0 doesn't include that
command.

## Try it on four small files

This example has one commission payment. Save these files in an empty
directory. The data is invented.

`capture_events.jsonl` holds what staff did in the old system, one event per
line. Each event needs `event_id`, `role` and `timestamp`. Include the time
zone.

```json title="capture_events.jsonl"
{"event_id":"evt_1","timestamp":"2026-12-01T14:00:00Z","role":"intake_clerk","app_name":"OldCommission","action_type":"enter_transaction","session_id":"s1","identifiers":{"policy_id":"POL-1"},"fields":{"state":"TX"}}
{"event_id":"evt_2","timestamp":"2026-12-01T14:06:00Z","role":"finance_reviewer","app_name":"OldCommission","action_type":"submit_payout","session_id":"s2","identifiers":{"policy_id":"POL-1"},"fields":{"state":"TX","rule_id":"R_TX_STD_12","commission_amount":"120.00"}}
```

`legacy_outputs.jsonl` holds what the old system produced, and
`candidate_outputs.jsonl` holds what the new one produced. `obligation_id`
pairs the records.

```json title="legacy_outputs.jsonl"
{"obligation_id":"OBL-1","policy_id":"POL-1","producer_id":"PRD-7","market":"TX","rule_id":"R_TX_STD_12","amount_cents":12000,"currency":"USD","status":"approved","metadata":{"upline_id":"PRD-2"}}
```

```json title="candidate_outputs.jsonl"
{"obligation_id":"OBL-1","policy_id":"POL-1","producer_id":"PRD-7","market":"TX","rule_id":"R_TX_STD_12","amount_cents":12000,"currency":"USD","status":"approved","metadata":{"upline_id":"PRD-2"}}
```

`rule_catalog.json` lists the rules that must be compared, by market.

```json title="rule_catalog.json"
{"rules": [{"rule_id": "R_TX_STD_12", "market": "TX"}]}
```

Run the three commands:

```bash
openadapt-parity link capture_events.jsonl -o linked_cases.json
openadapt-parity graph linked_cases.json -o library/
openadapt-parity compare \
  --legacy legacy_outputs.jsonl \
  --candidate candidate_outputs.jsonl \
  --catalog rule_catalog.json \
  --cases linked_cases.json \
  -o parity_report.json
```

`compare` prints `CUTOVER APPROVED` and exits with 0. Now change
`amount_cents` in the candidate file to `11999` and run `compare` again. It
prints `CUTOVER BLOCKED`, names `amount_mismatch_detected` and exits with 1.
Restore the amount and change `upline_id` instead. The amounts agree, but
`compare` still blocks with `relationship_mismatch_detected`.

## Link events into cases

```bash
openadapt-parity link capture_events.jsonl -o linked_cases.json
```

Your identifiers can have any names. `link` prints the ones it chose to name
cases, such as `policy_id` or `order_id`. Check that line first.

| Option | Use |
|---|---|
| `--primary-key KEY` | Name the identifier that defines a case. Repeat it in order of preference. |
| `--secondary-key KEY` | Name an identifier that several cases share, such as `rep_code`. Repeatable. |
| `--window-days DAYS` | Infer a link only to a case with an event this close in time. The default is 7. |
| `--resolutions FILE` | Apply links that a person chose. |

An event joins a case directly when it carries the case's identifier, or
when its references lead to exactly one case. Otherwise `link` scores it
against nearby cases that share an identifier with it. An event without a
clear best match goes to `flagged_ambiguous_events`, with a reason and the
possible cases.

To place a flagged event, write your decision to a JSONL file and link again:

```bash
echo '{"event_id": "evt_00042", "case_id": "CASE-POL-7"}' >> resolutions.jsonl
openadapt-parity link capture_events.jsonl \
  --resolutions resolutions.jsonl -o linked_cases.json
```

`link` exits with 2 if two decisions disagree, if the case doesn't exist or
if the event's own identifier names another case.

The confidence scores use default weights, not calibrated probabilities.
Check a sample of links from your own data.

## Find the repeated workflows

```bash
openadapt-parity graph linked_cases.json -o library/
```

`graph` needs no labels. It groups cases that follow the same or similar
steps, and marks the most common path, the alternatives and the paths that
usually end in an exception. It writes five files:

| File | Opens in |
|---|---|
| `workflow_library.html` | Any browser, offline |
| `operational_graph.json` | Any JSON tool. This is the full summary. |
| `operational_graph.jsonld` | JSON-LD 1.1 and RDF tools |
| `operational_graph.graphml` | Gephi, yEd and NetworkX |
| `operational_graph.cypher` | Neo4j, with `cypher-shell -f operational_graph.cypher` |

The HTML and JSON files contain case identifiers. Protect them as you would
the source data. The other three have no case identifiers, but their role, app,
rule and exception names come from your data.

### How labor is estimated

Events record when a step was saved, not how long it took. `graph` times each
step from the previous event in the same session and role, or else from the
previous step in the case. A gap over 15 minutes counts as 15. Change that
with `--idle-cap-minutes`.

Check `labor_estimate.steps_at_cap` in the JSON file. If most steps are at the
cap, the total mostly reflects the cap. Compare it with a few observed cases
before you use it for staffing.

Steps are ranked for automation by the average of up to four numbers:
frequency, estimated labor, amount at risk and the share of cases without an
exception. `factors` lists the ones your data supported.

## Compare the outputs

`compare` approves cutover only if all of these hold:

- Every old record has one new record with the same `obligation_id`. There are
  no extra records or repeated IDs.
- Amount, currency, status, policy, producer, market and rule are equal.
  Amounts are whole numbers in the currency's smallest unit, and there is no
  tolerance.
- Critical fields are equal, even if the amounts agree.
- Every catalog rule was compared at least once in each of its markets.
- Every rule in the data is in the catalog.
- The old output file and the catalog aren't empty.

Each record needs `obligation_id`, `rule_id` and `status`. A record without an
amount, such as a referral, must match on every top-level field.

### Critical fields

Critical fields record who or what a record is tied to. `compare` always
checks fields such as `upline_id`, `sponsor_id`, `parent_id`, `account_id` and
`routing_code`, and other fields with words such as sponsor, hierarchy or
account in their names. It finds them at any depth in the record or its
`metadata`.

Add your own with `--critical-field`, by name or by path:

```bash
openadapt-parity compare \
  --legacy legacy_outputs.jsonl \
  --candidate candidate_outputs.jsonl \
  --catalog rule_catalog.json \
  --cases linked_cases.json \
  --critical-field metadata.upline_id \
  -o parity_report.json
```

Naming a field that no record has blocks cutover, because the check can't be
made. Differences in other fields are counted in the report but don't block.

### Exit codes

| Code | Meaning |
|---|---|
| `0` | Cutover is approved. |
| `1` | Cutover is blocked. Read `blocking_reasons`. |
| `2` | An input or the command is invalid. |

When an input file is invalid or can't be read, `compare` also replaces the
report with a blocked one, so an earlier approval doesn't stay in place. A
wrong option, or an output path that names an input file, leaves any existing
report as it was. In a script, check the exit code as well as the report.

`link` and `graph` exit with 0 when they finish and 2 when an input or the
command is invalid.

## Read the report

`parity_report.json` has these top-level fields:

| Field | Contents |
|---|---|
| `schema_version` | Version of the report format |
| `cutover_approved` | `true` or `false` |
| `blocking_reasons` | Every reason cutover is blocked, or an empty list |
| `summary` | Counts of compared, matching, different, missing and extra records, and the total difference in the smallest currency unit |
| `coverage_map` | One row per market and rule, with its status and counts |
| `mismatches` | Each differing record, with both amounts and the first reason found |
| `details` | Field differences, missing and extra records, hashes and input errors |

### Coverage map

The coverage map shows which rules the comparison reached. Any status other
than `tested` blocks cutover.

| Status | Meaning |
|---|---|
| `tested` | At least one pair of records was compared, and all matched. |
| `mismatched` | At least one compared pair differs. |
| `seen` | The rule appears in old outputs or cases, but no pair was compared. |
| `never_observed` | No old output or case shows the rule. |

A rule missing from both the catalog and the data can't appear here. Have
someone who knows the old system review the catalog.

### Hashes of the compared data

Before you act on an approval, check that the files you are about to use are
the ones that were compared.

- `details.input_hashes` has the SHA-256 of each input file:
  `legacy_sha256`, `candidate_sha256`, `catalog_sha256` and `cases_sha256`.
- `details.compared_hashes` maps each `obligation_id` to the hash of its row in
  the new output. Missing, extra and repeated IDs have no entry. A row that
  differed does have one, so check `mismatches` too.

The report isn't signed. Anyone who can edit it can change the hashes, so
store it where they can't.

## Run the synthetic benchmark

The repository includes [invented data for a fictional insurer](https://github.com/OpenAdaptAI/OpenAdapt/tree/main/benchmarks/insurance_mga_legacy)
with known answers. It has 1,000 payment records and 44 market and rule pairs.

```bash
git clone --depth 1 https://github.com/OpenAdaptAI/OpenAdapt
cd OpenAdapt/benchmarks/insurance_mga_legacy/data
openadapt-parity link capture_events.jsonl -o /tmp/linked_cases.json
openadapt-parity compare --legacy legacy_outputs.jsonl \
  --candidate candidate_exact.jsonl --catalog rule_catalog.json \
  --cases /tmp/linked_cases.json -o /tmp/parity_report.json
```

All 1,000 records match, but `compare` exits with 1. One catalog rule,
`R_CA_CLAWBACK_90D`, never appears in the data, so nobody has compared it.
With `candidate_with_bug.jsonl`, the report also finds one amount that is one
cent low and one missing record.

These results show that the tool finds the planted errors. They don't predict
how it will perform on your data.

## MIT and commercial features

| MIT, in the public repository | Commercial, from OpenAdapt.AI |
|---|---|
| The `link`, `graph` and `compare` commands and their Python source | A managed recorder for employer-approved apps on many Windows and virtual desktops |
| The input, report and graph file formats | Deployment and health reporting for those recorders |
| The HTML workflow library | A review console where Finance approves payment batches and the switch |
| The synthetic insurance benchmark | Deployment support and agreements |

The MIT commands don't need an account or a commercial product. You can supply
events and outputs from any system that can write the file formats above. To
discuss the commercial features, [book a call](https://openadapt.ai/book).

## Related pages

- [Package README](https://github.com/OpenAdaptAI/OpenAdapt/blob/main/packages/parity/README.md),
  with the full linking and approval rules
- [Packages and what the MIT license covers](../reference/packages.md#what-the-mit-license-covers)
- [How a save is checked](../explanation/verification.md)
