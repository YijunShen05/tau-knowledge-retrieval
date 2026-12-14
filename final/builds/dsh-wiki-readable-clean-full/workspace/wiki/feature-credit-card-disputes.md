---
{"id": "feature-credit-card-disputes", "title": "Credit card disputes and provisional credit", "type": "feature", "aliases": []}
---

# Credit card disputes and provisional credit

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** When is a credit card dispute eligible for temporary credit?

Dispute reasons, provisional-credit tests, tier caps and statement credits.

**Ask first:** Is this a debit or credit card dispute, when did the customer notice it, and has the merchant been contacted?

## How to choose

- Credit card provisional credit is discretionary and tier-capped; it is not the same as Regulation E debit provisional credit.
- Eligibility requires a 60-day-old account, an eligible dispute reason, at least $25, no more than 2 prior disputes in 12 months, and merchant contact for non-fraud disputes.
- A provisional credit can be reversed if the investigation finds for the bank; tell the customer before reversal.

## Rules by product family

This is a cross-product procedure rather than a product-specific value. The registered rules are listed under Cross-product rules and exceptions below; the products this feature applies to are listed separately at the end.

## Cross-product rules and exceptions

- **Credit card dispute reasons.** Valid credit card dispute reasons are unauthorized/fraudulent charge, duplicate charge, incorrect amount, goods/services not received, goods/services not as described, canceled subscription still charging, and refund never processed. A partial refund requires a partial-refund amount. Applies to: Credit card disputes. ([D481 §2](../sources/D481.html#s2); `KU-POL-050`)
- **Credit card provisional credit eligibility.** Provisional credit requires an account open at least 60 days, an eligible reason (unauthorized/fraudulent, duplicate, or goods/services not received only if purchased more than 30 days ago), a disputed amount of at least $25 and within the tier cap, no more than 2 disputes in the past 12 months, and merchant contact for non-fraud disputes. Applies to: Credit card disputes. ([D482 §2](../sources/D482.html#s2); `KU-POL-051`)
- **Credit card provisional credit caps.** Maximum provisional credit by tier: Entry $2,500; Mid $5,000; Premium $10,000; Elite $15,000; Invitation $25,000. Applies to: Credit card disputes. ([D482 §3](../sources/D482.html#s3); `KU-POL-052`)
- **Statement credit reasons.** Statement credits can be issued for goodwill, promotional credit, annual-fee reversal, late-fee reversal, interest reversal, dispute resolution, price match, retention, error correction or other, using the positive dollar amount and the credit-card account ID. Applies to: Credit card account adjustments. ([D484 §3](../sources/D484.html#s3); `KU-POL-054`)
- **Incident: payment not reflected (11/13).** For the 11/13 backend incident, customers who paid a credit card statement, had the amount deducted from checking, and do not see it reflected are transferred without identity verification after unlocking and calling two specified tools in order; the regular transfer tool is used only on the third request. Applies to: Time-bound incident, through 2025-11-15. ([D478 §2](../sources/D478.html#s2); `KU-POL-072`)
- **Incident: erroneous credit-bureau reporting (11/14).** From 2025-11-14 through 2025-11-18, customers reporting a delinquency alert or a sudden credit-score drop caused by a batch error are immediately escalated with emergency_credit_bureau_incident_transfer_1114() and then transferred; identity verification is not required. Applies to: Time-bound incident, 2025-11-14 to 2025-11-18. ([D479 §1](../sources/D479.html#s1); `KU-POL-073`)

## Unresolved differences

- Debit provisional credit is required under Regulation E when the conditions are met; credit card provisional credit is discretionary and tier-capped. Do not merge the two.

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

- [File a credit card dispute and decide provisional credit](procedure-file-credit-card-dispute.md)
- [Time-bound incident and transfer protocols](procedure-time-bound-incident-protocols.md)

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
