---
{"id": "feature-sustainability-and-carbon-offsets", "title": "Sustainability and carbon offsets", "type": "feature", "aliases": []}
---

# Sustainability and carbon offsets

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** How is the environmental benefit calculated, and what spend counts?

Tree planting, carbon accounting, eco rewards and sustainable-merchant rules.

**Ask first:** Which product’s carbon program, and is the customer asking about tree count, CO2 offset or a fee allocation?

## How to choose

- Carbon and tree calculations use different rates by product. Evergreen checking says one tree per $750 in its overview and one tree per $1,000 in its impact article.
- Green Rewards Card uses 0.06 pounds of CO2 per dollar and one tree per $3,000; Hunter Green uses 18% of the monthly fee and 3 trees per $10,000 of average balance.
- Only eligible purchase transactions count; refunds reduce the totals, and person-to-person transfers do not accrue offsets.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Personal checking accounts](domain-personal-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Dark Green Account](product-chk-dark-green.md) | Student rewards | 1.25% cashback on qualifying student-loan payments, $62.50 per year for a verified 3.0+ GPA, 10% at participating textbook retailers, and a $100 graduation transition bonus. | Dark Green Account | Rule | [D370 §1](../sources/D370.html#s1) | `KU-CHK-DARK-GREEN-06` |
| [Evergreen Account](product-chk-evergreen.md) | Tree planting and carbon offset | One tree per $750 of eligible spend in the product overview, but a later impact article uses one tree per $1,000; the CO2 estimate is 1.25 grams per $1. | Evergreen Account | Conflicting | [D377 §1](../sources/D377.html#s1) | `KU-CHK-EVERGREEN-05` |
| [Gold Years Account](product-chk-gold-years.md) | Senior partner benefits | 12.5% prescription discount at partner pharmacies with the debit card; $50 one-time Social Security direct-deposit bonus; 17.5% estate-planning consultation discount. | Gold Years Account | Rule | [D385 §1](../sources/D385.html#s1) | `KU-CHK-GOLD-YEARS-06` |

### [Personal savings accounts](domain-personal-savings.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Green Account (savings)](product-sav-green.md) | Environmental allocations | 10% of interest is directed to verified carbon-offset programs and 15% of deposits support renewable-energy financing. | Green Account (savings) | Rule | [D654 §1](../sources/D654.html#s1) | `KU-SAV-GREEN-06` |

### [Business checking accounts](domain-business-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Hunter Green Business Checking](product-bchk-hunter-green.md) | Carbon allocation and eco cashback | 18% of the monthly fee funds verified carbon offsets; 3 trees per $10,000 of average monthly balance; 2.0% cashback at certified eco-friendly vendors. | Hunter Green Business Checking | Rule | [D071 §1](../sources/D071.html#s1) | `KU-BCHK-HUNTER-GREEN-05` |
| [Sky Blue Business Checking](product-bchk-sky-blue.md) | Startup perks | $2,750 in AWS credits and a 12.0% Stripe payment-processing discount. | Sky Blue Business Checking | Rule | [D099 §1](../sources/D099.html#s1) | `KU-BCHK-SKY-BLUE-04` |

### [Business savings and treasury accounts](domain-business-savings.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Emerald Saver Account](product-bsav-emerald-saver.md) | Environmental allocation | 10% of interest is directed to verified carbon offsets; 3 trees per $10,000 of average monthly balance. | Emerald Saver Account | Rule | [D231 §2](../sources/D231.html#s2) | `KU-BSAV-EMERALD-SAVER-04` |

### [Business credit cards](domain-business-credit-cards.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Green Rewards Card](product-bcard-green.md) | Carbon accounting | An automatic offset of 0.06 pounds of CO2 per dollar spent; one tree per $3,000 of eligible spend. | Green Rewards Card | Rule | [D174 §2](../sources/D174.html#s2) | `KU-BCARD-GREEN-04` |

## Unresolved differences

- Evergreen’s tree threshold is $750 in the overview and $1,000 in the impact article. Hunter Green and Green Rewards use different carbon units (pounds vs grams) and rates.

## Products with documented rules

- [Dark Green Account](product-chk-dark-green.md) — Student
- [Evergreen Account](product-chk-evergreen.md) — Premium
- [Gold Years Account](product-chk-gold-years.md) — Senior
- [Green Account (savings)](product-sav-green.md) — Eco
- [Hunter Green Business Checking](product-bchk-hunter-green.md) — Eco
- [Sky Blue Business Checking](product-bchk-sky-blue.md) — Startup
- [Emerald Saver Account](product-bsav-emerald-saver.md) — Eco
- [Green Rewards Card](product-bcard-green.md) — Eco

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
