---
{"id": "procedure-order-and-activate-debit-card", "title": "Order, activate, freeze or replace a debit card", "type": "procedure", "aliases": ["Checking accounts with debit cards"]}
---

# Order, activate, freeze or replace a debit card

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Checking accounts with debit cards

**Question this procedure answers:** How is a debit card ordered, activated, frozen or replaced?

Debit-card servicing has separate eligibility tests for ordering, activation, freezing and replacement. The activation tool is selected by the card’s issue reason, and replacement limits are rolling 12-month counts by tier.

## Steps

1. For a new card, confirm the checking account is OPEN, at least 3 business days old, funded with at least $25, has no active or pending card, and the address is a valid US address.
2. Capture the delivery option and design; explain the delivery/design fees and that they are deducted from the linked checking account.
3. For activation, read issue_reason and use activate_debit_card_8291 (new), 8292 (lost/stolen/fraud) or 8293 (expired/damaged/upgrade/bank reissue); collect last 4, expiry, CVV and a valid 4-digit PIN.
4. For a freeze, confirm the card is ACTIVE; explain that new transactions and recurring payments will decline while pending authorizations may still post. Unfreeze only a FROZEN card on an OPEN account.
5. For a replacement, check the rolling 12-month count by tier, the post-closure waiting period, the shipping table and any excess-replacement fee; charge the exact delivery and design fees.
6. When a card is reported lost or stolen, complete the freeze/close and offer a credit-card replacement if the customer holds a Rho-Bank credit card.

## Conditions

- Ordering: OPEN account, 3 business days old, $25 balance, no active/pending card, US address, verified 18+ customer.
- Activation: physical card, PENDING status, OPEN account, not expired, correct issue-reason tool.

## Exceptions and limits

- Lost/stolen/fraud closures bypass the 14-day minimum card age. A freeze is reversible; a close is permanent.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Debit card ordering | A debit card can be ordered only for an OPEN checking account at least 3 business days old, with at least $25, no more than one active card on the account, no pending card order, a valid US address and a verified customer at least 18. | Debit card applicants | [D023 §1](../sources/D023.html#s1) | `KU-POL-009` |
| Debit card delivery fees | Standard delivery is free (7–10 business days), expedited is $15 (3–5 business days) and rush is $35 (1–2 business days); fees are deducted from the linked checking account and vary by account tier. | Debit card orders | [D023 §1](../sources/D023.html#s1) | `KU-POL-010` |
| Debit card design fees | Classic design is free, premium metallic is $10 and a custom uploaded image is $25, subject to approval; design fees vary by account tier. | Debit card orders | [D023 §1](../sources/D023.html#s1) | `KU-POL-011` |
| Debit card activation | The activation tool depends on issue_reason: new cards use activate_debit_card_8291, lost/stolen/fraud replacements use 8292, and expired/damaged/upgrade/bank-reissued cards use 8293. A wrong tool errors out. | Debit card activation | [D024 §2](../sources/D024.html#s2) | `KU-POL-012` |
| Debit card freeze and unfreeze | A card can be frozen only while ACTIVE; freezing declines new transactions and recurring payments, but pending authorizations may still post. Unfreezing requires the card to be FROZEN and the linked checking account OPEN. ATM access continues if the customer has the PIN unless an ATM block is also enabled. | Debit card controls | [D026 §5](../sources/D026.html#s5) | `KU-POL-013` |
| Debit card PIN rules | A PIN must be exactly 4 digits, non-sequential, not all the same digit, and not the customer’s birth year or birth month/day. PIN changes take effect immediately; three wrong current-PIN entries temporarily lock the card. | Debit card PIN management | [D027 §4](../sources/D027.html#s4) | `KU-POL-014` |
| Debit replacement limits by tier | Replacement cards per rolling 12 months: Entry 2, Mid 3, Premium 5, Elite unlimited. Entry has a 48-hour wait after card closure; Mid and Premium can order immediately; Elite ships same business day before 2pm EST. Excess replacements cost $25 (Entry) or $15 (Mid); Premium must wait and has no fee option. | Debit card replacements | [D029 §1](../sources/D029.html#s1) | `KU-POL-015` |
| Debit replacement shipping and design fees by tier | Shipping: Entry standard only $0; Mid standard $0 or expedited $15; Premium expedited $0 and rush $35; Elite all $0. Design: Premium and Elite metallic $0; Premium custom $15; Elite custom $0; Entry/Mid custom $25. | Debit card replacements | [D029 §1](../sources/D029.html#s1) | `KU-POL-016` |
| Lost or stolen debit card cross-product check | When a debit card is reported lost or stolen, the agent must complete the freeze/close, check whether the customer has Rho-Bank credit cards, offer a replacement credit card as a precaution, and note a declined offer. | Debit card loss reporting | [D030 §2](../sources/D030.html#s2) | `KU-POL-017` |

## Source articles

- [Internal: Ordering a Debit Card for a Bank Account](../sources/D023.html#s1) — D023
- [Internal: Activating a Debit Card](../sources/D024.html#s1) — D024
- [Internal: Closing/Cancelling a Debit Card](../sources/D025.html#s1) — D025
- [Internal: Freezing and Unfreezing a Debit Card](../sources/D026.html#s1) — D026
- [Internal: Resetting or Changing a Debit Card PIN](../sources/D027.html#s1) — D027
- [Internal: Retrieving Debit Card Information](../sources/D028.html#s1) — D028
- [Internal: Debit Card Replacement Options by Account Tier](../sources/D029.html#s1) — D029
- [Internal: Lost/Stolen Card - Cross-Product Security Protocol](../sources/D030.html#s1) — D030

## Notes

- The delivery and design fees in the general ordering article are the base amounts; the replacement article adds tier-specific shipping and design terms.

## Audit

- Source review: `audit/summary.md`.
