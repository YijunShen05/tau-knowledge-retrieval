---
{"id": "procedure-close-bank-account", "title": "Close a bank account", "type": "procedure", "aliases": ["Personal and business checking or savings"]}
---

# Close a bank account

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Personal and business checking or savings

**Question this procedure answers:** Can this account be closed now, and what fee and notice apply?

Closure is tier-driven. The balance must cover the early-closure fee or be zero, there must be no pending transactions, and business accounts have linked-account preconditions.

## Steps

1. Verify the customer and confirm the account status is OPEN with no pending transactions.
2. Identify the product tier from the relevant closure schedule (personal checking, personal savings, business checking or business savings).
3. Confirm the balance is at least the early-closure fee, or exactly zero if no fee applies. The fee is deducted from the balance; there is no alternative payment method.
4. Apply the notice period and any approval requirement (supervisor review or manager approval for higher tiers).
5. Check linked-account preconditions: business checking requires linked business savings to be closed first; business savings requires at least one active business checking account to remain.
6. Call close_bank_account_7392 and confirm the closure and any fee deducted.

## Conditions

- OPEN status; no pending transactions; balance covers the fee or is zero; notice period observed.

## Exceptions and limits

- Dark Green and Purple are not listed in the tier-specific personal checking closure schedule, so no early-closure fee is asserted for them.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Personal checking closure tiers | Early-closure fees and notice by personal checking tier: Entry (Light Blue, Light Green, Green Fee-Free) $15 within 30 days, no notice; Mid (Blue, Green checking) $25 within 60 days, 3 days; Premium (Evergreen) $50 within 90 days, 7 days; Elite (Bluest) $100 within 180 days, 14 days. The balance must cover the fee or be zero and there must be no pending transactions. | Personal checking accounts | [D005 §2](../sources/D005.html#s2) | `KU-POL-005` |
| Personal savings closure tiers | Early-closure fees and notice by personal savings tier: Entry (Bronze) $20 within 60 days, 1 day; Mid (Silver, Silver Plus) $35 within 90 days, 5 days; Premium (Gold, Gold Plus, Gold Years) $75 within 180 days, 10 days; Elite (Platinum, Platinum Plus, Diamond Elite) $150 within 270 days, 21 days and manager approval. | Personal savings accounts | [D006 §2](../sources/D006.html#s2) | `KU-POL-006` |
| Business checking closure tiers | Early-closure fees and notice by business checking tier: Entry (Navy Blue) $50 within 60 days, 7 days; Mid (True Blue, Sky Blue) $100 within 90 days, 14 days; Premium (Cobalt Blue) $200 within 180 days, 21 days and supervisor review; Elite (accounts with credit lines over $100,000) $400 within 270 days, 30 days and manager approval. Linked open business savings accounts must be closed first. | Business checking accounts | [D007 §2](../sources/D007.html#s2) | `KU-POL-007` |
| Business savings closure tiers | Early-closure fees and notice by business savings tier: Entry (Bronze Saver) $75 within 90 days, 10 days; Mid (Silver Saver) $125 within 120 days, 14 days; Premium (Gold Saver) $250 within 180 days, 21 days and supervisor review; Elite (Platinum Reserve) $500 within 270 days, 30 days and manager approval. At least one active business checking account must remain. | Business savings accounts | [D008 §2](../sources/D008.html#s2) | `KU-POL-008` |

## Source articles

- [Internal: Closing Personal Checking Accounts](../sources/D005.html#s1) — D005
- [Internal: Closing Personal Savings Accounts](../sources/D006.html#s1) — D006
- [Internal: Closing Business Checking Accounts](../sources/D007.html#s1) — D007
- [Internal: Closing Business Savings Accounts](../sources/D008.html#s1) — D008
- [What to Know Before Closing Your Account](../sources/D020.html#s1) — D020

## Notes

- The general closure article describes the fee/balance mechanics but not the product-specific amounts; the four tier schedules supply those.

## Audit

- Source review: `audit/summary.md`.
