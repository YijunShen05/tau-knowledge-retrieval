---
{"id": "feature-everyone-pay", "title": "Everyone Pay and person-to-person payments", "type": "feature", "aliases": []}
---

# Everyone Pay and person-to-person payments

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** Can I send this person money now, how much, and can I cancel it?

Sending limits, speed and fees, cancellation, QR, scheduled, split and blocking rules.

**Ask first:** Is the account new or verified, which flow is being used (send, QR, scheduled or split), and has the payment been claimed?

## How to choose

- Limits depend on account status, not just product: new accounts $750/day and $7,500/month; verified accounts $3,500/day and $35,000/month. QR, scheduled and split flows have their own caps.
- Standard delivery is within 12 hours; instant delivery costs $0.75 in most articles. The cancellation window is 17 minutes.
- Blocking prevents requests and sends in both directions and notifies the blocked user; re-blocking after an unblock requires a 12-hour wait.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Payments and membership](domain-payments-and-membership.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Everyone Pay](product-everyone-pay.md) | Sending limits by account status | New accounts: $750 per day and $7,500 per month. Verified accounts: $3,500 per day and $35,000 per month. Both caps apply at once. | Everyone Pay | Rule | [D587 §1](../sources/D587.html#s1) | `KU-EVERYONE-PAY-01` |
| [Everyone Pay](product-everyone-pay.md) | Instant and standard delivery | Standard transfers settle within 12 hours; instant transfers deliver immediately and carry a $0.75 fee (one article also describes a 0.75% percentage option). | Everyone Pay | Conflicting | [D558 §1](../sources/D558.html#s1) | `KU-EVERYONE-PAY-02` |
| [Everyone Pay](product-everyone-pay.md) | Cancellation window | A payment can be canceled within 17 minutes of submission if it has not been claimed or posted. | Everyone Pay | Rule | [D563 §1](../sources/D563.html#s1) | `KU-EVERYONE-PAY-03` |
| [Everyone Pay](product-everyone-pay.md) | Contacts and verification | Contacts must be verified before the first transaction; the contact cap is rendered as “$550 contacts”, which is malformed. | Everyone Pay | Conflicting | [D557 §2](../sources/D557.html#s2) | `KU-EVERYONE-PAY-04` |
| [Everyone Pay](product-everyone-pay.md) | QR transfers | QR payments are capped at $1,250 per transfer and $3,000 per day; a QR is valid for 17 (unit omitted). | Everyone Pay | Conflicting | [D572 §2](../sources/D572.html#s2) | `KU-EVERYONE-PAY-05` |
| [Everyone Pay](product-everyone-pay.md) | Scheduled payments | Up to 30 active schedules; minimum 4 days between occurrences (unit omitted); maximum $3,000 per payment; editing locks 13 hours before an occurrence; up to 3 auto-retries. | Everyone Pay | Conflicting | [D579 §1](../sources/D579.html#s1) | `KU-EVERYONE-PAY-06` |
| [Everyone Pay](product-everyone-pay.md) | Split-the-bill | Up to 30 participants; maximum split total $5,500; payment due 16 (unit omitted); automatic reminders every 4 (unit omitted). | Everyone Pay | Conflicting | [D594 §1](../sources/D594.html#s1) | `KU-EVERYONE-PAY-07` |
| [Everyone Pay](product-everyone-pay.md) | Blocking | Blocking prevents payment requests and sends, hides the user from suggestions and notifies the blocked user. The maximum blocked-user count is rendered as “$275”, and re-blocking requires a 12-hour wait. | Everyone Pay | Conflicting | [D602 §1](../sources/D602.html#s1) | `KU-EVERYONE-PAY-08` |
| [Everyone Pay](product-everyone-pay.md) | Limit increases | Request a higher limit in account settings; review takes up to 4 days; temporary boosts can be up to 30.0% of the current limit. | Everyone Pay | Rule | [D591 §1](../sources/D591.html#s1) | `KU-EVERYONE-PAY-09` |

## Unresolved differences

- Instant transfer fee is $0.75 in most articles but one says “$0.75 dollars or a percentage fee of 0.75%”. Contact cap, blocked-user cap and several time values are malformed or missing units.

## Products with documented rules

- [Everyone Pay](product-everyone-pay.md) — Payments

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
