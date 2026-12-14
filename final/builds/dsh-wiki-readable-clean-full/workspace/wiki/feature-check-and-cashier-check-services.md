---
{"id": "feature-check-and-cashier-check-services", "title": "Checks, cashier’s checks and stop payments", "type": "feature", "aliases": []}
---

# Checks, cashier’s checks and stop payments

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** What does a cashier’s check or stop payment cost?

Check orders, official checks, stop-payment fees and returned-deposit charges.

**Ask first:** Which product and which instrument: cashier’s check, stop payment or returned deposit?

## How to choose

- Cashier’s checks and stop payments are priced per item and vary widely: $5–$10 for a cashier’s check and $15–$30 for a stop payment.
- Returned deposits are a separate fee and can apply even when the customer did not write the check.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Personal checking accounts](domain-personal-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Bluest Account](product-chk-bluest.md) | Official checks and safe-deposit discount | Cashier’s checks are $0; safe-deposit-box rental is discounted 75%; stop-payment requests are $0. | Bluest Account | Rule | [D350 §1](../sources/D350.html#s1) | `KU-CHK-BLUEST-10` |
| [Dark Green Account](product-chk-dark-green.md) | Cashier’s check and stop payment | Cashier’s check $5; stop payment $15. | Dark Green Account | Rule | [D372 §3](../sources/D372.html#s3) | `KU-CHK-DARK-GREEN-09` |
| [Green Fee-Free Account](product-chk-green-fee-free.md) | Cashier’s check and stop payment | Cashier’s check $8; stop payment $25. | Green Fee-Free Account | Rule | [D408 §1](../sources/D408.html#s1) | `KU-CHK-GREEN-FEE-FREE-08` |
| [Light Blue Account](product-chk-light-blue.md) | Cashier’s check and stop payment | Cashier’s check $10; stop payment $30. | Light Blue Account | Rule | [D414 §1](../sources/D414.html#s1) | `KU-CHK-LIGHT-BLUE-07` |
| [Light Green Account](product-chk-light-green.md) | Cashier’s check and stop payment | Cashier’s check $5; stop payment $15. | Light Green Account | Rule | [D427 §3](../sources/D427.html#s3) | `KU-CHK-LIGHT-GREEN-09` |
| [Purple Account](product-chk-purple.md) | Cashier’s check and stop payment | Cashier’s check $8; stop payment $25. | Purple Account | Rule | [D436 §3](../sources/D436.html#s3) | `KU-CHK-PURPLE-08` |

## Unresolved differences

- Cashier’s-check fees range from $0 (Bluest) to $10 (Light Blue, Purple), and stop-payment fees from $0 (Bluest) to $30 (Blue, Light Blue).

## Products with documented rules

- [Bluest Account](product-chk-bluest.md) — Elite
- [Dark Green Account](product-chk-dark-green.md) — Student
- [Green Fee-Free Account](product-chk-green-fee-free.md) — Entry
- [Light Blue Account](product-chk-light-blue.md) — Entry
- [Light Green Account](product-chk-light-green.md) — Teen
- [Purple Account](product-chk-purple.md) — Travel

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
