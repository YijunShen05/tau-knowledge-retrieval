---
{"id": "feature-account-closing", "title": "Account closing", "type": "feature", "aliases": []}
---

# Account closing

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** What does it take to close this account, and what fee applies?

Pre-closure balance rules, notice periods, early-closure fees and linked-account steps.

**Ask first:** Is this a bank account or a credit card, what tier is it, and does the customer need same-day closure or can notice run?

## How to choose

- Bank-account closure has a tier-specific early-closure fee and notice period; credit-card closure has a different rule set (zero balance, 60-day age, 45-day rewards window, 37-day annual-fee refund).
- The fee is deducted from the account balance, so the balance must cover it or be zero, and there must be no pending transactions.
- Business savings closure requires at least one active business checking account to remain; business checking closure requires linked business savings to be closed first.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Personal checking accounts](domain-personal-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Blue Account](product-chk-blue.md) | Early closure fee and notice | $25 if closed within 60 days, with a 3-day notice period (Mid tier). | Blue Account | Rule | [D005 §2](../sources/D005.html#s2) | `KU-CHK-BLUE-12` |
| [Bluest Account](product-chk-bluest.md) | Early closure fee and notice | $100 if closed within 180 days, with a 14-day notice period (Elite tier). | Bluest Account | Rule | [D005 §2](../sources/D005.html#s2) | `KU-CHK-BLUEST-11` |
| [Evergreen Account](product-chk-evergreen.md) | Early closure fee and notice | $50 if closed within 90 days, with a 7-day notice period (Premium tier). | Evergreen Account | Rule | [D005 §2](../sources/D005.html#s2) | `KU-CHK-EVERGREEN-08` |
| [Gold Years Account](product-chk-gold-years.md) | Early closure fee and notice | $75 if closed within 180 days, with a 10-day notice period (Premium tier). | Gold Years Account | Rule | [D006 §2](../sources/D006.html#s2) | `KU-CHK-GOLD-YEARS-09` |
| [Green Account (checking)](product-chk-green.md) | Early closure fee and notice | $25 if closed within 60 days, with a 3-day notice period (Mid tier). | Green Account (checking) | Rule | [D005 §2](../sources/D005.html#s2) | `KU-CHK-GREEN-08` |
| [Green Fee-Free Account](product-chk-green-fee-free.md) | Early closure fee and notice | $15 if closed within 30 days, with a 0-day notice period (Entry tier). | Green Fee-Free Account | Rule | [D005 §2](../sources/D005.html#s2) | `KU-CHK-GREEN-FEE-FREE-09` |
| [Light Blue Account](product-chk-light-blue.md) | Early closure fee and notice | $15 if closed within 30 days, with a 0-day notice period (Entry tier). | Light Blue Account | Rule | [D005 §2](../sources/D005.html#s2) | `KU-CHK-LIGHT-BLUE-08` |
| [Light Green Account](product-chk-light-green.md) | Early closure fee and notice | $15 if closed within 30 days, with a 0-day notice period (Entry tier). | Light Green Account | Rule | [D005 §2](../sources/D005.html#s2) | `KU-CHK-LIGHT-GREEN-10` |

## Cross-product rules and exceptions

- **Personal checking closure tiers.** Early-closure fees and notice by personal checking tier: Entry (Light Blue, Light Green, Green Fee-Free) $15 within 30 days, no notice; Mid (Blue, Green checking) $25 within 60 days, 3 days; Premium (Evergreen) $50 within 90 days, 7 days; Elite (Bluest) $100 within 180 days, 14 days. The balance must cover the fee or be zero and there must be no pending transactions. Applies to: Personal checking accounts. ([D005 §2](../sources/D005.html#s2); `KU-POL-005`)
- **Personal savings closure tiers.** Early-closure fees and notice by personal savings tier: Entry (Bronze) $20 within 60 days, 1 day; Mid (Silver, Silver Plus) $35 within 90 days, 5 days; Premium (Gold, Gold Plus, Gold Years) $75 within 180 days, 10 days; Elite (Platinum, Platinum Plus, Diamond Elite) $150 within 270 days, 21 days and manager approval. Applies to: Personal savings accounts. ([D006 §2](../sources/D006.html#s2); `KU-POL-006`)
- **Business checking closure tiers.** Early-closure fees and notice by business checking tier: Entry (Navy Blue) $50 within 60 days, 7 days; Mid (True Blue, Sky Blue) $100 within 90 days, 14 days; Premium (Cobalt Blue) $200 within 180 days, 21 days and supervisor review; Elite (accounts with credit lines over $100,000) $400 within 270 days, 30 days and manager approval. Linked open business savings accounts must be closed first. Applies to: Business checking accounts. ([D007 §2](../sources/D007.html#s2); `KU-POL-007`)
- **Business savings closure tiers.** Early-closure fees and notice by business savings tier: Entry (Bronze Saver) $75 within 90 days, 10 days; Mid (Silver Saver) $125 within 120 days, 14 days; Premium (Gold Saver) $250 within 180 days, 21 days and supervisor review; Elite (Platinum Reserve) $500 within 270 days, 30 days and manager approval. At least one active business checking account must remain. Applies to: Business savings accounts. ([D008 §2](../sources/D008.html#s2); `KU-POL-008`)
- **Credit card closure eligibility.** A credit card can be closed only with a $0.00 balance after pending transactions post, at least 60 days of account age, no pending replacement order, and no other blocker. Unredeemed rewards remain redeemable for 45 days; an annual fee is fully refunded if closure occurs within 37 days of the fee posting. Applies to: Credit card accounts. ([D454 §1](../sources/D454.html#s1); `KU-POL-043`)
- **Credit card retention sequence.** If an eligible customer asks to close, the retention flow checks closure-reason history, logs the reason, then offers: annual-fee waiver for 2+ year customers, downgrade to a no-annual-fee card for shorter tenure, rewards review, or a goodwill credit. If the customer declines, process the closure without pressure. Applies to: Credit card retention. ([D456 §4](../sources/D456.html#s4); `KU-POL-044`)
- **Credit card downgrade.** A customer can downgrade a personal card to the Bronze Rewards Card or a business card to the Business Bronze Rewards Card when they want to avoid an annual fee. Credit limit, account number and account history are preserved, and unredeemed rewards transfer at the same value. Applies to: Credit card product changes. ([D461 §4](../sources/D461.html#s4); `KU-POL-045`)

## Unresolved differences

- The personal checking and savings tier schedules list different fee amounts and windows. A product not listed in its schedule (Dark Green, Purple) has no documented early-closure fee.

## Products with documented rules

- [Blue Account](product-chk-blue.md) — Mid
- [Bluest Account](product-chk-bluest.md) — Elite
- [Evergreen Account](product-chk-evergreen.md) — Premium
- [Gold Years Account](product-chk-gold-years.md) — Senior
- [Green Account (checking)](product-chk-green.md) — Mid
- [Green Fee-Free Account](product-chk-green-fee-free.md) — Entry
- [Light Blue Account](product-chk-light-blue.md) — Entry
- [Light Green Account](product-chk-light-green.md) — Teen

## Procedures

- [Close a bank account](procedure-close-bank-account.md)
- [Close or downgrade a credit card](procedure-close-or-downgrade-credit-card.md)

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
