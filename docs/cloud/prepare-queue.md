---
description: Practice signing off a dental claim in Prepare, verify the decision and follow up on the portal result.
---

# Prepare sign-off queue

[Review sample queue](https://app.openadapt.ai/prepare?demo=1){ .md-button .md-button--primary }

The demo uses synthetic cards. It lets you record a decision without
sending a claim to a carrier.

## Review the sample claim

1. In **Queue**, find **Dental claim pre-determination (CDT D2740 crown)**
   for Oakville Dental and Sun Life. If another card is first, use the
   office and portal filters or **Skip** through the cards.
2. Expand **Matched fields & details**. Compare the proposed policy,
   certificate, procedure and fee with the sample evidence. Read the
   conflict and rule SOP-4.2 before choosing a value.
3. For **Patient Date of Birth**, choose **Patient DOB** for the dependent.
   For **Payment Direction**, the sample agreement calls for
   **Assignment to Provider**. Review both answers.
4. Choose **Approve sample** if the proposal matches. To practice
   refusing instead, open **Reject** and select a reason. If an **Undo**
   option appears, let the decision finish before checking it.
5. Open **Receipts**. Under **Sample decision records**, find your
   **Approved** or **Rejected** decision by office, portal and time.
   Expand **JSON** to compare the action and field choices. Choose
   **Verify** on that row.

| Result | What it proves |
|---|---|
| **Signature verified** | The Ed25519 signature and SHA-256 digest match. Compare the key ID with the signing key you trust. |
| **Digest matches (unsigned)** | The decision matches its digest. There is no signature to establish who wrote it. |
| **Mismatch** | Verification failed. Keep the record for investigation and contact the workspace administrator. |

The decision records permission or refusal. Only the portal result can
confirm the submission. **Trust** shows aggregate activity, separate from
the evidence for a particular decision.

## Review live work

A workspace administrator grants reviewer access and configures the
workflow to stage specific actions. The authorized runner sends those
proposals to [Prepare](https://app.openadapt.ai/prepare). The integration
uses an authenticated `POST /api/prepare` with `type` set to `enqueue`
and a redacted `card` for the workspace. Check for `201` and the accepted
card before asking staff to review it. Connecting a runner alone doesn't
stage its saves. Cloud-dispatched Flow runs use `not_gated`
for [local approval](../how-to/run.md#3-choose-how-saves-are-approved).

Review only work assigned to your role. Compare masked references with
the actual record inside your approved environment. Choose **Approve action**
only after checking the values.
An organization admin or owner can decide, unless the card requires the owner.
**Waiting in app** means the live session is waiting. A **Paused** session
uses the decision when it resumes. Contact the
team lead if another reviewer must decide.

After approval, [check run results](https://app.openadapt.ai/dashboard/runs)
and compare the carrier response with the saved fields. For **Waiting for
confirmation** (`SUBMITTED_PENDING_RECONCILIATION`) the carrier may have
received the claim.
Keep it on hold, reopen it in the portal and document what you find before
retrying. Escalate a timeout or rejection to the workflow owner. A
[run receipt](verify-a-receipt.md) describes the execution separately.

## Keyboard shortcuts

| Key | Action |
|---|---|
| `1` to `9` | Choose an option for the active field |
| `A` | Approve when required answers are complete |
| `R` | Toggle the rejection menu, then choose a reason |
| `S` | Rotate the current card to the back when multiple filtered cards remain. This does not reassign it. |
