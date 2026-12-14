---
{"id": "feature-buy-now-pay-later", "title": "Buy now, pay later", "type": "feature", "aliases": []}
---

# Buy now, pay later

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** How do BNPL plans work, and which terms are actually documented?

Installment terms, limits, fees, eligibility and what the documents leave unknown.

**Ask first:** Which BNPL tier, and does the supplied body actually state the term, fee and limit or is the field a placeholder?

## How to choose

- Only BNPL Diamond has a usable numeric structure in the supplied corpus: 12-month standard term, 7–18 month flexibility, 12.49% APR, 3-month intro, 2.5% late fee, 25 plans.
- Bronze, Gold, Platinum and Silver are predominantly “[value not available]” placeholders. Their titles mention terms the body does not state; the wiki records the conflict and does not fill the gaps.
- “Interest-free” or “0% intro” claims in a title are not treated as confirmed if the body’s rate field is unavailable.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Buy now, pay later](domain-buy-now-pay-later.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [BNPL Bronze](product-bnpl-bronze.md) | Documented values | The body renders the credit limit, minimum purchase, installment count, interval, term, interest rate, late fee, allowed channels, maximum active plans and merchant fee as “[value not available]”. No term is asserted for Bronze. | BNPL Bronze | Unknown | [D295 §1](../sources/D295.html#s1) | `KU-BNPL-BRONZE-01` |
| [BNPL Bronze](product-bnpl-bronze.md) | Title-only claim | The article title says “$500 Credit Limit and Minimum Purchase Amount”, but the body does not state the $500 limit. The title claim is recorded as unconfirmed, not as a rule. | BNPL Bronze | Unknown | [D289 §1](../sources/D289.html#s1) | `KU-BNPL-BRONZE-02` |
| [BNPL Bronze](product-bnpl-bronze.md) | Unknown installment structure | The body does not state the number of installments or the total term; the title refers to “4 Installments Over 6 Weeks” but the schedule fields are placeholders. | BNPL Bronze | Unknown | [D290 §1](../sources/D290.html#s1) | `KU-BNPL-BRONZE-03` |
| [BNPL Bronze](product-bnpl-bronze.md) | Unknown late-fee cap | The late-fee amount and maximum late fees per plan are placeholders. | BNPL Bronze | Unknown | [D292 §1](../sources/D292.html#s1) | `KU-BNPL-BRONZE-04` |
| [BNPL Diamond](product-bnpl-diamond.md) | Standard and flexible term | Default 12-month repayment term; a custom term of 7 to 18 whole months can be selected. | BNPL Diamond | Rule | [D299 §1](../sources/D299.html#s1) | `KU-BNPL-DIAMOND-01` |
| [BNPL Diamond](product-bnpl-diamond.md) | APR and intro period | 12.49% standard APR; purchases may be interest-free for 3 months from plan start. | BNPL Diamond | Rule | [D300 §1](../sources/D300.html#s1) | `KU-BNPL-DIAMOND-02` |
| [BNPL Diamond](product-bnpl-diamond.md) | Late fee | 2.5% of the overdue installment amount per missed due date until cured. | BNPL Diamond | Rule | [D300 §3](../sources/D300.html#s3) | `KU-BNPL-DIAMOND-03` |
| [BNPL Diamond](product-bnpl-diamond.md) | Concurrent plan cap | Up to 25 active Diamond repayment plans at a time. | BNPL Diamond | Rule | [D298 §2](../sources/D298.html#s2) | `KU-BNPL-DIAMOND-04` |
| [BNPL Diamond](product-bnpl-diamond.md) | Eligibility and exposure limits | Eligible segment HIGH_SPEND_RETAIL; average monthly spend at least “$502500.00”; enterprise annual revenue at least “$50125000.00”; total outstanding capped at “$2505000.00”. These are malformed numeric strings, so the intended amounts are unresolved. | BNPL Diamond | Conflicting | [D296 §2](../sources/D296.html#s2) | `KU-BNPL-DIAMOND-05` |
| [BNPL Diamond](product-bnpl-diamond.md) | Concierge disputes | Dedicated concierge dispute support with an initial response within 36 hours when enabled. | BNPL Diamond | Rule | [D302 §2](../sources/D302.html#s2) | `KU-BNPL-DIAMOND-06` |
| [BNPL Gold](product-bnpl-gold.md) | Documented values | Credit range, eligible segment, intro APR, intro period, standard APR, purchase range, term, active-plan cap, late fee and auto-debit settings are all “[value not available]”. | BNPL Gold | Unknown | [D305 §1](../sources/D305.html#s1) | `KU-BNPL-GOLD-01` |
| [BNPL Gold](product-bnpl-gold.md) | Unknown repayment structure | The standard term and installment schedule are placeholders; the article does not state a definite number of months. | BNPL Gold | Unknown | [D309 §1](../sources/D309.html#s1) | `KU-BNPL-GOLD-02` |
| [BNPL Platinum](product-bnpl-platinum.md) | Documented product framing | The article titles describe 6-month financing, a variable APR built from an index plus margin, purchase protection and prepayment rules, but the body supplies “[value not available]” for the term, rates, amounts and fees. | BNPL Platinum | Unknown | [D321 §1](../sources/D321.html#s1) | `KU-BNPL-PLATINUM-01` |
| [BNPL Platinum](product-bnpl-platinum.md) | Unknown purchase-protection terms | The reimbursement rate, per-item cap, annual cap and claim window are all placeholders. | BNPL Platinum | Unknown | [D324 §1](../sources/D324.html#s1) | `KU-BNPL-PLATINUM-02` |
| [BNPL Platinum](product-bnpl-platinum.md) | Unknown prepayment penalty | Whether prepayment is allowed and any penalty percentage are placeholders. | BNPL Platinum | Unknown | [D326 §2](../sources/D326.html#s2) | `KU-BNPL-PLATINUM-03` |
| [BNPL Silver](product-bnpl-silver.md) | Documented values | Whether a soft credit check is required, the purchase range, maximum term, payment cadence, processing fee, late fee and soft-check cap are all “[value not available]”. | BNPL Silver | Unknown | [D329 §2](../sources/D329.html#s2) | `KU-BNPL-SILVER-01` |
| [BNPL Silver](product-bnpl-silver.md) | Unknown cost structure | The APR, processing fee and late fee per installment are placeholders. | BNPL Silver | Unknown | [D331 §1](../sources/D331.html#s1) | `KU-BNPL-SILVER-02` |

## Cross-product rules and exceptions

- **BNPL dashboard fields are placeholders.** The management dashboard’s active-plan count, outstanding balance, overdue count, date filters and projection fields are all “[value not available]”. The dashboard workflow is documented, but no threshold or total is asserted. Applies to: BNPL Management Dashboard. ([D312 §1](../sources/D312.html#s1); `KU-POL-086`)
- **BNPL early-payment rewards are placeholders.** Whether early-payment rewards are enabled, the minimum days early, the reward type, rate and cap are placeholders. No reward amount is asserted. Applies to: BNPL Management Dashboard. ([D316 §1](../sources/D316.html#s1); `KU-POL-087`)

## Unresolved differences

- Bronze, Gold, Platinum and Silver bodies are placeholders; titles mention terms the body does not state. Diamond’s numeric thresholds are malformed (“$502500.00”, “$50125000.00”, “$2505000.00”).

## Products with documented rules

- [BNPL Bronze](product-bnpl-bronze.md) — Entry
- [BNPL Diamond](product-bnpl-diamond.md) — Enterprise
- [BNPL Gold](product-bnpl-gold.md) — Mid
- [BNPL Platinum](product-bnpl-platinum.md) — Premium
- [BNPL Silver](product-bnpl-silver.md) — Entry

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
