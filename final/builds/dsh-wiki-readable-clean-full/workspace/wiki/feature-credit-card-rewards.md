---
{"id": "feature-credit-card-rewards", "title": "Card rewards and categories", "type": "feature", "aliases": []}
---

# Card rewards and categories

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** How much cash back or points does a purchase earn?

Credit and debit card earn rates, bonus categories, exclusions, rounding and payout thresholds.

**Ask first:** Which card or account, what merchant category posted, and was the purchase returned, pending or a cash equivalent?

## How to choose

- Read the earn rate, the qualifying category and the exclusions together. A merchant’s submitted category controls, not what the customer bought.
- Returns reverse rewards; pending transactions do not earn; cash advances, fees, interest and cash equivalents generally do not earn.
- Rewards are stored as points. For cash-back cards, 1 point = $0.01; points are floored, not rounded up.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Business checking accounts](domain-business-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Cobalt Blue Business Checking](product-bchk-cobalt-blue.md) | Debit card cashback | 1.0% cashback on eligible debit card purchases. | Cobalt Blue Business Checking | Rule | [D063 §1](../sources/D063.html#s1) | `KU-BCHK-COBALT-BLUE-05` |

### [Personal credit cards](domain-personal-credit-cards.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Bronze Rewards Card](product-card-bronze.md) | Earn rate and redemption | 1.0% cash back on eligible purchases; redeem once the available balance reaches $17. | Bronze Rewards Card | Rule | [D447 §1](../sources/D447.html#s1) | `KU-CARD-BRONZE-01` |
| [Bronze Rewards Card](product-card-bronze.md) | Promotional APR | 0% APR on carried balances for the first 12 months; reverts to 20.49%. | Bronze Rewards Card | Rule | [D453 §1](../sources/D453.html#s1) | `KU-CARD-BRONZE-05` |
| [Diamond Elite Card](product-card-diamond-elite.md) | Earn rate and redemption | 5.0% cash back on all eligible purchases; redeem once the available balance reaches $5. | Diamond Elite Card | Rule | [D504 §1](../sources/D504.html#s1) | `KU-CARD-DIAMOND-ELITE-01` |
| [Diamond Elite Card](product-card-diamond-elite.md) | Invitation promo | $50,000 in eligible purchases within 1 month waives the $495 annual fee and adds a $5,000 statement credit. | Diamond Elite Card | Rule | [D510 §1](../sources/D510.html#s1) | `KU-CARD-DIAMOND-ELITE-06` |
| [EcoCard](product-card-eco.md) | Earn rates | 5 points per dollar at qualifying green merchants and 1 point per dollar on other purchases; points redeem at $0.01. | EcoCard | Rule | [D512 §1](../sources/D512.html#s1) | `KU-CARD-ECO-01` |
| [EcoCard](product-card-eco.md) | Green exclusions | Target, Amazon and EV charging outside the three certified networks (Tesla Supercharger, ChargePoint, EVgo) earn the standard 1 point per dollar. | EcoCard | Rule | [D514 §1](../sources/D514.html#s1) | `KU-CARD-ECO-05` |
| [EcoCard](product-card-eco.md) | New-customer promos | 2,000 bonus points after $5,000 in eligible purchases in the first month; 0% APR for the first 12 billing cycles for accounts opened 2024-10-01 through 2025-03-31. | EcoCard | Rule | [D519 §2](../sources/D519.html#s2) | `KU-CARD-ECO-06` |
| [Gold Rewards Card](product-card-gold.md) | Earn rate and redemption | 2.5% cash back on all purchases; redeem once the balance reaches $15. | Gold Rewards Card | Rule | [D522 §1](../sources/D522.html#s1) | `KU-CARD-GOLD-01` |
| [Platinum Rewards Card](product-card-platinum.md) | Earn rate and redemption | 10.0% cash back on all eligible purchases in the earning article; the article title says 4%; redeem at $15. | Platinum Rewards Card | Conflicting | [D528 §1](../sources/D528.html#s1) | `KU-CARD-PLATINUM-01` |
| [Silver Rewards Card](product-card-silver.md) | Earn rates | 4.0% cash back on travel and software/SaaS purchases coded in those categories; 1.0% on other purchases. | Silver Rewards Card | Rule | [D538 §1](../sources/D538.html#s1) | `KU-CARD-SILVER-01` |
| [Silver Rewards Card](product-card-silver.md) | New-customer offers | $500 statement credit after $2,000 in the first month (offer window 2025-01-01 to 2025-06-30); 0% APR for the first year. | Silver Rewards Card | Rule | [D546 §1](../sources/D546.html#s1) | `KU-CARD-SILVER-06` |
| [Crypto-Cash Back Card](product-card-crypto.md) | Earn rate | 2.0% on eligible purchases. | Crypto-Cash Back Card | Rule | [D493 §2](../sources/D493.html#s2) | `KU-CARD-CRYPTO-01` |

### [Business credit cards](domain-business-credit-cards.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Business Bronze Rewards Card](product-bcard-bronze.md) | Earn rate and redemption | 1.0% cash back on eligible purchases; redeem once the available rewards balance reaches $37. | Business Bronze Rewards Card | Rule | [D128 §1](../sources/D128.html#s1) | `KU-BCARD-BRONZE-01` |
| [Business Bronze Rewards Card](product-bcard-bronze.md) | Exclusions | Specified merchants earn 0%; specified SaaS merchants earn 1% for the first 12 months and 0% on auto-renewals afterward. | Business Bronze Rewards Card | Rule | [D129 §1](../sources/D129.html#s1) | `KU-BCARD-BRONZE-05` |
| [Business Bronze Rewards Card](product-bcard-bronze.md) | New-customer offer | $500 statement credit after $10,000 in net purchases within the first 2 months. | Business Bronze Rewards Card | Rule | [D127 §5](../sources/D127.html#s5) | `KU-BCARD-BRONZE-06` |
| [Business Gold Rewards Card](product-bcard-gold.md) | Earn rates | 2.5% cash back on qualifying operations spending and 1.0% on everything else, based on the merchant category code. | Business Gold Rewards Card | Rule | [D139 §1](../sources/D139.html#s1) | `KU-BCARD-GOLD-01` |
| [Business Platinum Rewards Card](product-bcard-platinum.md) | Earn rates | 4.0% on travel, software and media/advertising purchases coded in those categories; 1.5% on everything else. | Business Platinum Rewards Card | Rule | [D149 §1](../sources/D149.html#s1) | `KU-BCARD-PLATINUM-01` |
| [Business Silver Rewards Card](product-bcard-silver.md) | Earn rates | 10.0% cash back on eligible travel and software purchases; 1.0% on other purchases. | Business Silver Rewards Card | Rule | [D161 §1](../sources/D161.html#s1) | `KU-BCARD-SILVER-01` |
| [Business Silver Rewards Card](product-bcard-silver.md) | Double cash-back promo | New customers earn 2x on all purchases for the first 6 months, including 20% on travel/software and 2% on other purchases during the promo. | Business Silver Rewards Card | Rule | [D171 §1](../sources/D171.html#s1) | `KU-BCARD-SILVER-05` |
| [Green Rewards Card](product-bcard-green.md) | Earn rates | 3.0% cash back at qualifying sustainable/eco-friendly merchants and 1.0% on other purchases. | Green Rewards Card | Rule | [D176 §1](../sources/D176.html#s1) | `KU-BCARD-GREEN-01` |
| [Silver Zoom Card](product-bcard-silver-zoom.md) | Earn rates and fuel discount | 3.0% on transportation/logistics purchases, 1.0% on other purchases, and a 10.0% fuel price reduction at participating stations. | Silver Zoom Card | Rule | [D183 §2](../sources/D183.html#s2) | `KU-BCARD-SILVER-ZOOM-01` |
| [Silver Zoom Card](product-bcard-silver-zoom.md) | Promotions | 0% APR on fuel purchases for the first year for accounts opened 2025-09-15 through 2025-12-31; a triple cash-back promo for 9 months after a qualifying claim. | Silver Zoom Card | Rule | [D192 §1](../sources/D192.html#s1) | `KU-BCARD-SILVER-ZOOM-05` |

## Cross-product rules and exceptions

- **Cash back dispute process.** A customer who believes cash back is wrong should run submit_cash_back_dispute_0589(user_id, transaction_id) with the specific transaction. The agent confirms the transaction ID but does not collect card details. Applies to: Credit card rewards. ([D470 §2](../sources/D470.html#s2); `KU-POL-053`)
- **Rewards categories.** Valid credit card reward categories are Travel, Software, Media, Green/Sustainable, Operations, Transportation, Groceries, Dining, Entertainment, Utilities, Shopping and Other. Each card chooses its own bonus categories and rates. Applies to: Credit card rewards. ([D472 §1](../sources/D472.html#s1); `KU-POL-055`)
- **Points and cash-back representation.** Rewards are stored as points after a legacy migration. For cash-back cards 1 point = $0.01; the EcoCard is the only true points card (sustainability points), also redeemable at $0.01 per point. Applies to: Credit card rewards. ([D473 §1](../sources/D473.html#s1); `KU-POL-056`)
- **Rewards rounding.** All rewards points are rounded down to the nearest whole number; fractional points are truncated, never rounded up. Applies to: Credit card rewards. ([D474 §1](../sources/D474.html#s1); `KU-POL-057`)

## Unresolved differences

- Platinum Rewards Card is titled “Earning 4% Cash Back” but its earning article and two other articles say 10%. The conflict is unresolved; the card page shows both.
- Business Platinum pays 4% on travel/software/media and 1.5% elsewhere; Business Silver pays 10% on travel/software and 1% elsewhere. Higher headline rate does not mean higher tier.

## Products with documented rules

- [Cobalt Blue Business Checking](product-bchk-cobalt-blue.md) — Premium
- [Business Bronze Rewards Card](product-bcard-bronze.md) — Entry
- [Business Gold Rewards Card](product-bcard-gold.md) — Premium
- [Business Platinum Rewards Card](product-bcard-platinum.md) — Elite
- [Business Silver Rewards Card](product-bcard-silver.md) — Mid
- [Green Rewards Card](product-bcard-green.md) — Eco
- [Silver Zoom Card](product-bcard-silver-zoom.md) — Fleet
- [Bronze Rewards Card](product-card-bronze.md) — Entry
- [Diamond Elite Card](product-card-diamond-elite.md) — Invitation
- [EcoCard](product-card-eco.md) — Eco
- [Gold Rewards Card](product-card-gold.md) — Premium
- [Platinum Rewards Card](product-card-platinum.md) — Elite
- [Silver Rewards Card](product-card-silver.md) — Mid
- [Crypto-Cash Back Card](product-card-crypto.md) — Crypto

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
