---
{"id": "feature-cash-management-and-sweeps", "title": "Cash management and automatic sweeps", "type": "feature", "aliases": []}
---

# Cash management and automatic sweeps

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** How is excess operating cash moved into savings or investments?

Nightly sweeps, target balances, sweep caps, investment sweeps and treasury tooling.

**Ask first:** Is this the checking-to-savings sweep or the investment sweep, and what target balance is configured?

## How to choose

- Automatic sweep moves excess checking into an eligible savings account; the default checking target is $500, the minimum sweep is 50, and the cap is 60 sweeps per month.
- Gold Plus Saver and Gold Plus Account add an investment sweep above $50,000; this is a different program from the checking-to-savings sweep.
- Sweep fees are $0.00 in the documented program, but the sweep amount unit is missing in one article.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Personal savings accounts](domain-personal-savings.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Gold Plus Savings Account](product-sav-gold-plus.md) | Investment sweep | When the end-of-day available balance exceeds $50,000, the excess may move automatically to a linked investment account. | Gold Plus Savings Account | Rule | [D646 §2](../sources/D646.html#s2) | `KU-SAV-GOLD-PLUS-03` |

### [Business checking accounts](domain-business-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Beige Business Checking](product-bchk-beige.md) | API, ERP and sweeps | $100,000 API calls per month; auto-fund sweeps trigger at $50,000 with up to 30 eligible external sources or targets. | Beige Business Checking | Rule | [D055 §1](../sources/D055.html#s1) | `KU-BCHK-BEIGE-06` |
| [True Blue Business Checking](product-bchk-true-blue.md) | Treasury and payroll | Treasury-services integration $0.00 per month; 100 bulk-payment templates; 20% payroll-processing discount; one-business-hour initial support response. | True Blue Business Checking | Rule | [D110 §1](../sources/D110.html#s1) | `KU-BCHK-TRUE-BLUE-06` |

### [Business savings and treasury accounts](domain-business-savings.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Gold Plus Saver Account](product-bsav-gold-plus-saver.md) | Investment sweep | Balances above $50,000 become eligible to sweep to a linked investment account. | Gold Plus Saver Account | Rule | [D239 §2](../sources/D239.html#s2) | `KU-BSAV-GOLD-PLUS-SAVER-03` |
| [Gold Saver Account](product-bsav-gold-saver.md) | Automated sweep from checking | A checking target of $1,000 is maintained; excess above it can sweep to savings, with a $100 minimum sweep and a $0.00 sweep fee. | Gold Saver Account | Rule | [D246 §3](../sources/D246.html#s3) | `KU-BSAV-GOLD-SAVER-03` |
| [Platinum Reserve Account](product-bsav-platinum-reserve.md) | Liquidity reporting | Up to 30 custom liquidity reports per month; API access is requested from administrative settings. | Platinum Reserve Account | Rule | [D267 §2](../sources/D267.html#s2) | `KU-BSAV-PLATINUM-RESERVE-04` |

## Cross-product rules and exceptions

- **Automatic sweep setup.** Automatic sweep has a $0.00 activation fee and $0.00 monthly service fee; the customer sets a checking target minimum and a minimum sweep amount. Applies to: Automatic Sweep program. ([D207 §1](../sources/D207.html#s1); `KU-POL-063`)
- **Automatic sweep thresholds and caps.** The default target checking balance is $500, the minimum sweep amount is 50 (currency unit omitted) and the program supports up to 60 sweep transfers per month. Applies to: Automatic Sweep program. ([D208 §1](../sources/D208.html#s1); `KU-POL-064`)
- **Automatic sweep eligibility.** Only a designated eligible savings account can receive sweep deposits; the article’s wording suggests non-Bronze accounts are not eligible, but the sentence is garbled and is not treated as a definitive product rule. Applies to: Automatic Sweep program. ([D209 §2](../sources/D209.html#s2); `KU-POL-065`)
- **Sweep timing and reverse sweeps.** The sweep runs at 11:00 PM and evaluates the checking balance at that time. If reverse sweeps are enabled and checking drops below target after the sweep, funds can be returned from savings subject to availability. Applies to: Automatic Sweep program. ([D206 §1](../sources/D206.html#s1); `KU-POL-082`)
- **Pausing or disabling a sweep.** Pausing stops new sweep transfers; disabling removes active configurations. Reverse sweeps do not occur while paused or disabled, and the $0.00 service charge ceases after cancellation. Applies to: Automatic Sweep program. ([D211 §3](../sources/D211.html#s3); `KU-POL-083`)

## Unresolved differences

- The checking-to-savings sweep and the investment sweep are different programs. Gold Plus uses a $50,000 investment threshold; Gold Saver uses a $1,000 checking target and $100 minimum sweep.

## Products with documented rules

- [Gold Plus Savings Account](product-sav-gold-plus.md) — Premium
- [Beige Business Checking](product-bchk-beige.md) — Enterprise
- [True Blue Business Checking](product-bchk-true-blue.md) — Premium
- [Gold Plus Saver Account](product-bsav-gold-plus-saver.md) — Premium
- [Gold Saver Account](product-bsav-gold-saver.md) — Mid
- [Platinum Reserve Account](product-bsav-platinum-reserve.md) — Enterprise

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
