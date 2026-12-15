---
description: Review a held action in OpenAdapt Cloud before submission and follow up on an uncertain save.
---

# Prepare sign-off queue

Open [Prepare in OpenAdapt Cloud](https://app.openadapt.ai/prepare) to
review actions waiting for your team. To practice with sample cards, open
the [demo queue](https://app.openadapt.ai/prepare?demo=1).

## Review a held action

1. In **Inbox**, filter by office, portal or role. Choose a card assigned
   to you. A live run waits for your decision. A parked run picks it up
   when it resumes.
2. In **Sign-Off Queue**, read why the runner paused. Compare the proposed
   fields with the intended record in the app. A card uses masked
   identifiers, field references and allowed choices. Keep private values
   in the app.
3. Resolve each highlighted field. Choose **Approve & Sign Off** only if
   the record, values and action match. If they disagree, reject the card
   and select the reason. Skip it if another reviewer needs to decide.
4. Check the result after submission. Approval alone doesn't confirm a save.

## Reconciliation and signed receipts

For `SUBMITTED_PENDING_RECONCILIATION`, leave the submission on hold.
Reopen the record in the portal and compare the saved fields. Record what
you found before anyone attempts the action again.

Open the [signed receipt](verify-a-receipt.md) to check the signer and the
recorded outcome. The SHA-256 digest of a decision identifies the reviewed
payload. The receipt's Ed25519 signature authenticates the signed report.

## Keyboard shortcuts

| Key | Action |
|---|---|
| `1` to `9` | Choose an option for the highlighted field |
| `A` | Approve when all required fields have answers |
| `R` | Reject |
| `S` | Skip |

## Who manages the queue

Workspace administrators set team access and review policies. Use
**Trust and Progress** to review unresolved items and masking activity.
For deployment options, see [data handling](../security/data-handling.md)
and [commercial controls](../reference/packages.md#what-the-mit-license-covers).
