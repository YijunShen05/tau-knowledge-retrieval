---
{"id": "feature-credit-limit-increases", "title": "Credit limit increases", "type": "feature", "aliases": []}
---

# Credit limit increases

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** Do I qualify for a higher credit limit, and by how much?

Account-age, utilization, payment-history and maximum-increase rules by tier.

**Ask first:** What is the card tier, current limit, utilization and date of the last approved increase?

## How to choose

- All three tests must pass: account age, cooldown after the last approved request, and utilization below the tier ceiling.
- Denied requests do not start a cooldown. The maximum increase is a percentage of the current limit: 25% Entry, 50% Mid/Premium.
- One article renders the Entry age and cooldown as “$120”; read them as 120 days, but note the malformed source.

## Rules by product family

This is a cross-product procedure rather than a product-specific value. The registered rules are listed under Cross-product rules and exceptions below; the products this feature applies to are listed separately at the end.

## Cross-product rules and exceptions

- **CLI eligibility by tier.** All three tests must be met: minimum account age 120/90/60 days (Entry/Mid/Premium), cooldown 120/90/60 days after an approved request, and utilization below 70%/80%/90%. Denied requests do not start a cooldown. Applies to: Credit limit increase requests. ([D458 §2](../sources/D458.html#s2); `KU-POL-046`)
- **CLI payment history and maximum increase.** Consecutive on-time payment months required: Entry 6, Mid 3, Premium 3. Maximum increase per request: 25% of the current limit for Entry, 50% for Mid and Premium. Applies to: Credit limit increase requests. ([D459 §2](../sources/D459.html#s2); `KU-POL-047`)

## Unresolved differences

- Entry-tier account age and cooldown are rendered as “$120” days in one article; read as 120 days while noting the malformed source.

## Where this feature applies

These links establish scope, not a product-specific rule. The operative rule is above or in the linked procedure.

- [Bronze Rewards Card](product-card-bronze.md) — Entry
- [Diamond Elite Card](product-card-diamond-elite.md) — Invitation
- [EcoCard](product-card-eco.md) — Eco
- [Gold Rewards Card](product-card-gold.md) — Premium
- [Platinum Rewards Card](product-card-platinum.md) — Elite
- [Silver Rewards Card](product-card-silver.md) — Mid
- [Crypto-Cash Back Card](product-card-crypto.md) — Crypto
- [Business Bronze Rewards Card](product-bcard-bronze.md) — Entry
- [Business Gold Rewards Card](product-bcard-gold.md) — Premium
- [Business Platinum Rewards Card](product-bcard-platinum.md) — Elite
- [Business Silver Rewards Card](product-bcard-silver.md) — Mid
- [Green Rewards Card](product-bcard-green.md) — Eco
- [Silver Zoom Card](product-bcard-silver-zoom.md) — Fleet

## Procedures

- [Request a credit limit increase](procedure-request-credit-limit-increase.md)

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
