---
{"id": "product-bnpl-diamond", "title": "BNPL Diamond", "type": "product", "aliases": ["Diamond BNPL", "enterprise BNPL"]}
---

# BNPL Diamond

[Home](index.md) · [Buy now, pay later](domain-buy-now-pay-later.md) · [All products](product-index.md)

**Product family:** Buy now, pay later · **Tier:** Enterprise

**Question this page answers:** What rules, prices and limits apply to this product?

Enterprise BNPL with a 12-month standard term, 7–18 month flexibility, 12.49% APR, a 3-month intro period and 25 concurrent plans.

## Rules by area

Rules are grouped by the feature area they answer. A single rule is stated as a paragraph; related rules are short bullets. Each rule keeps its exact source section and stable unit reference. Tags such as *Conflicting*, *Unknown*, *Estimate* or *Time-bound* mark source uncertainty or a bounded scope.

## Buy now, pay later

### [Buy now, pay later](feature-buy-now-pay-later.md)

- **Standard and flexible term.** Default 12-month repayment term; a custom term of 7 to 18 whole months can be selected. ([D299 §1](../sources/D299.html#s1); `KU-BNPL-DIAMOND-01`)
- **APR and intro period.** 12.49% standard APR; purchases may be interest-free for 3 months from plan start. ([D300 §1](../sources/D300.html#s1); `KU-BNPL-DIAMOND-02`)
- **Late fee.** 2.5% of the overdue installment amount per missed due date until cured. ([D300 §3](../sources/D300.html#s3); `KU-BNPL-DIAMOND-03`)
- **Concurrent plan cap.** Up to 25 active Diamond repayment plans at a time. ([D298 §2](../sources/D298.html#s2); `KU-BNPL-DIAMOND-04`)
- *Conflicting.* **Eligibility and exposure limits.** Eligible segment HIGH_SPEND_RETAIL; average monthly spend at least “$502500.00”; enterprise annual revenue at least “$50125000.00”; total outstanding capped at “$2505000.00”. These are malformed numeric strings, so the intended amounts are unresolved. ([D296 §2](../sources/D296.html#s2); `KU-BNPL-DIAMOND-05`)
- **Concierge disputes.** Dedicated concierge dispute support with an initial response within 36 hours when enabled. ([D302 §2](../sources/D302.html#s2); `KU-BNPL-DIAMOND-06`)

## Open questions in the source

- “$502500.00”, “$50125000.00” and “$2505000.00” appear to concatenate two values; the intended thresholds are unresolved and no comma-normalized amount is asserted.
- The accounting-platform field is “QUICKBOOKS_XERO_SAP_NETSUITE”, which appears to be several platform names joined; the article does not state whether all four are supported.

## Features on this page

- [Buy now, pay later](feature-buy-now-pay-later.md)

## Other buy now, pay later

- [BNPL Bronze](product-bnpl-bronze.md) — Entry
- [BNPL Gold](product-bnpl-gold.md) — Mid
- [BNPL Platinum](product-bnpl-platinum.md) — Premium
- [BNPL Silver](product-bnpl-silver.md) — Entry

## Source articles for this product

- [BNPL Diamond: Eligibility Segments and Minimum Spend Requirements Explained](../sources/D296.html#s1) — D296
- [BNPL Diamond: Enterprise Revenue Criteria and High-Limit Qualification](../sources/D297.html#s1) — D297
- [BNPL Diamond: Understanding Your Maximum BNPL Limit and Concurrent Plans](../sources/D298.html#s1) — D298
- [BNPL Diamond: 12-Month Standard Term and Flexible Repayment Options](../sources/D299.html#s1) — D299
- [BNPL Diamond: APR, Introductory Interest-Free Period, and Late Payment Fees](../sources/D300.html#s1) — D300
- [BNPL Diamond: Integrating with Accounting Tools and Supported Platforms](../sources/D301.html#s1) — D301
- [BNPL Diamond: Concierge Dispute Support, Response Times, and What to Expect](../sources/D302.html#s1) — D302
- [BNPL Diamond: How to Apply, Get Approved, and Start Using Your Plan](../sources/D303.html#s1) — D303

## Audit

- Rule ledger: `audit/units.jsonl` — every rule on this page is registered there.
- Source review: `audit/summary.md`.
