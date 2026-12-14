---
{"id": "feature-direct-deposit", "title": "Direct deposit", "type": "feature", "aliases": []}
---

# Direct deposit

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** When will a paycheck post, and can it be split?

Setup, posting timing, paycheck splitting and early-availability claims.

**Ask first:** Who is the payer, what pay date did they give, and has the customer confirmed the account and routing numbers?

## How to choose

- Posting time is controlled by the payer’s payroll schedule, not by the bank. Most deposits post between 6 AM and 9 AM on the pay date.
- Early direct deposit and paycheck splitting are product features, not universal rules. Check the specific account article.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Personal savings accounts](domain-personal-savings.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Silver Plus Savings Account](product-sav-silver-plus.md) | Direct-deposit APY bonus | +0.25% while direct deposit is active. | Silver Plus Savings Account | Rule | [D693 §4](../sources/D693.html#s4) | `KU-SAV-SILVER-PLUS-03` |

## Cross-product rules and exceptions

- **Direct deposit timing.** Employer direct deposits usually post between 6 AM and 9 AM on the scheduled pay date; some employers process 1–2 business days before the official pay date. A missing deposit is usually a timing issue, not a lost payment. Applies to: Direct deposit. ([D366 §1](../sources/D366.html#s1); `KU-POL-032`)
- **Direct deposit setup and splitting.** The customer provides the account and routing numbers to the payer. Paycheck splitting can direct portions to checking, savings or other eligible internal accounts; changes generally apply to future pay cycles as determined by the payer. Applies to: Direct deposit. ([D362 §2](../sources/D362.html#s2); `KU-POL-077`)

## Products with documented rules

- [Silver Plus Savings Account](product-sav-silver-plus.md) — Mid

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
