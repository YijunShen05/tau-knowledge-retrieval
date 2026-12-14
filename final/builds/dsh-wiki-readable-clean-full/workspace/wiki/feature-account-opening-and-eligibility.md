---
{"id": "feature-account-opening-and-eligibility", "title": "Account opening and eligibility", "type": "feature", "aliases": []}
---

# Account opening and eligibility

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** Who can open this account, and what must be true first?

Age, verification, tenure, account-count and funding conditions for new accounts.

**Ask first:** Is this a personal or business account, what is the customer’s age, and how many accounts of this type are already open?

## How to choose

- Check age, verification, existing-account count, tenure and balances together; opening fails if any one condition is unmet.
- Personal and business account rules differ: business checking requires a personal checking relationship, and business savings requires an older, funded business checking account.
- Promotional recommendation priorities are time-bound and do not override the customer’s stated requirements.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Personal checking accounts](domain-personal-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Dark Green Account](product-chk-dark-green.md) | Age eligibility | Primary holder must be at least 17 and no older than 26. | Dark Green Account | Rule | [D367 §2](../sources/D367.html#s2) | `KU-CHK-DARK-GREEN-01` |
| [Gold Years Account](product-chk-gold-years.md) | Age eligibility | Minimum age 62. | Gold Years Account | Rule | [D392 §1](../sources/D392.html#s1) | `KU-CHK-GOLD-YEARS-01` |
| [Light Green Account](product-chk-light-green.md) | Age and guardian rules | Primary holder must be 13–24; a parent or guardian is required for a minor. At 24 the account moves to an eligible adult checking option when the automatic-transition setting is on. | Light Green Account | Rule | [D423 §2](../sources/D423.html#s2) | `KU-CHK-LIGHT-GREEN-01` |

### [Personal savings accounts](domain-personal-savings.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Diamond Elite Savings Account](product-sav-diamond-elite.md) | Invitation and balance threshold | Invitation only; the customer should maintain at least $250,000 and request a review after doing so. | Diamond Elite Savings Account | Rule | [D622 §3](../sources/D622.html#s3) | `KU-SAV-DIAMOND-ELITE-01` |

### [Business savings and treasury accounts](domain-business-savings.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Business Bronze Saver](product-bsav-bronze-saver.md) | Linked checking requirement | A linked Rho-Bank business checking account is required. | Business Bronze Saver | Rule | [D215 §1](../sources/D215.html#s1) | `KU-BSAV-BRONZE-SAVER-03` |

### [Personal credit cards](domain-personal-credit-cards.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Bronze Rewards Card](product-card-bronze.md) | Credit threshold | Minimum credit score 640. | Bronze Rewards Card | Rule | [D446 §1](../sources/D446.html#s1) | `KU-CARD-BRONZE-03` |
| [Diamond Elite Card](product-card-diamond-elite.md) | Invitation criteria | Invitation only; a credit score of at least 780 is expected, but an invitation is not guaranteed. | Diamond Elite Card | Rule | [D502 §1](../sources/D502.html#s1) | `KU-CARD-DIAMOND-ELITE-03` |
| [EcoCard](product-card-eco.md) | Credit threshold | No minimum credit score is required (the source records 0). | EcoCard | Rule | [D511 §1](../sources/D511.html#s1) | `KU-CARD-ECO-03` |
| [Gold Rewards Card](product-card-gold.md) | Credit and membership requirements | Minimum credit score 720 and an active Rho Bank Plus premium subscription. | Gold Rewards Card | Rule | [D522 §1](../sources/D522.html#s1) | `KU-CARD-GOLD-03` |
| [Platinum Rewards Card](product-card-platinum.md) | Credit threshold | Minimum credit score 750. | Platinum Rewards Card | Rule | [D527 §7](../sources/D527.html#s7) | `KU-CARD-PLATINUM-03` |
| [Silver Rewards Card](product-card-silver.md) | Credit threshold | Minimum credit score 680. | Silver Rewards Card | Rule | [D537 §1](../sources/D537.html#s1) | `KU-CARD-SILVER-03` |
| [Crypto-Cash Back Card](product-card-crypto.md) | Credit threshold | Minimum credit score 660. | Crypto-Cash Back Card | Rule | [D501 §1](../sources/D501.html#s1) | `KU-CARD-CRYPTO-03` |

### [Business credit cards](domain-business-credit-cards.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Business Bronze Rewards Card](product-bcard-bronze.md) | Credit and PAYDEX thresholds | Minimum personal FICO 660; a PAYDEX score of 20 or higher is helpful but not required for newer businesses. | Business Bronze Rewards Card | Rule | [D127 §1](../sources/D127.html#s1) | `KU-BCARD-BRONZE-03` |
| [Business Gold Rewards Card](product-bcard-gold.md) | Credit and PAYDEX thresholds | Minimum personal score 735 and PAYDEX 67 for established businesses. | Business Gold Rewards Card | Rule | [D138 §1](../sources/D138.html#s1) | `KU-BCARD-GOLD-03` |
| [Business Platinum Rewards Card](product-bcard-platinum.md) | Credit and PAYDEX thresholds | Minimum personal score 765 and PAYDEX 77 for established businesses. | Business Platinum Rewards Card | Rule | [D148 §1](../sources/D148.html#s1) | `KU-BCARD-PLATINUM-03` |
| [Business Silver Rewards Card](product-bcard-silver.md) | Credit and PAYDEX thresholds | Minimum personal FICO 700; established businesses may qualify with PAYDEX at least 47. | Business Silver Rewards Card | Rule | [D160 §1](../sources/D160.html#s1) | `KU-BCARD-SILVER-03` |
| [Green Rewards Card](product-bcard-green.md) | Credit and PAYDEX thresholds | Minimum FICO 690; established businesses are also evaluated at PAYDEX 42. | Green Rewards Card | Rule | [D173 §1](../sources/D173.html#s1) | `KU-BCARD-GREEN-03` |
| [Silver Zoom Card](product-bcard-silver-zoom.md) | Credit and PAYDEX thresholds | Minimum personal score 680 and PAYDEX 57 for logistics businesses. | Silver Zoom Card | Rule | [D190 §1](../sources/D190.html#s1) | `KU-BCARD-SILVER-ZOOM-03` |

## Cross-product rules and exceptions

- **Personal checking accounts.** To open a personal checking account the customer must be verified, at least 18, hold no more than 4 personal checking accounts, and have no checking account closed for cause in the past 6 months. Applies to: Personal checking applicants. ([D001 §1](../sources/D001.html#s1); `KU-POL-001`)
- **Personal savings accounts.** A personal savings account requires verification, at least one active Rho-Bank checking account held 14 days, fewer than 5 personal savings accounts, and no accounts in collections or with negative balances. If the opening deposit is not transferred immediately, the account must be funded within 30 days or it is closed. Applies to: Personal savings applicants. ([D002 §1](../sources/D002.html#s1); `KU-POL-002`)
- **Business checking accounts.** A business checking account requires verification, at least one OPEN personal checking account, no more than 6 business checking accounts, no CLOSED accounts, and an existing checking balance of at least $500. Applies to: Business checking applicants. ([D003 §1](../sources/D003.html#s1); `KU-POL-003`)
- **Business savings accounts.** A business savings account requires verification, an OPEN business checking account at least 30 days old with at least $2,500, fewer than 4 business savings accounts, and no negative balances. If the opening deposit is deferred, the account must be funded within 30 days or it is closed. Applies to: Business savings applicants. ([D004 §1](../sources/D004.html#s1); `KU-POL-004`)
- **Business checking recommendation priority (Nov 2025).** From 2025-11-01 to 2025-11-30, when several business checking accounts meet all stated requirements, recommend Sky Blue first and Lime Green second; only recommend another account if neither fits. Applies to: Agent recommendations, November 2025. ([D013 §1](../sources/D013.html#s1); `KU-POL-067`)
- **Business checking recommendation priority (Oct–Nov 2025).** From 2025-10-12 to 2025-11-12, when several business checking accounts meet all stated requirements, recommend Lime Green first and Hunter Green second. Applies to: Agent recommendations, October–November 2025. ([D014 §1](../sources/D014.html#s1); `KU-POL-068`)
- **Business savings recommendation priority (Nov 2025).** From 2025-11-01 to 2025-11-30, when several business savings accounts meet all stated requirements, recommend Gold Saver first and Silver Plus Saver second. Applies to: Agent recommendations, November 2025. ([D015 §1](../sources/D015.html#s1); `KU-POL-069`)
- **Business savings recommendation priority (Oct–Nov 2025).** From 2025-10-12 to 2025-11-12, when several business savings accounts meet all stated requirements, recommend Gold Plus Saver first and Silver Plus Saver second. Applies to: Agent recommendations, October–November 2025. ([D016 §1](../sources/D016.html#s1); `KU-POL-070`)

## Unresolved differences

- Personal checking: age 18+ and at most 4 accounts. Personal savings: 14 days of checking tenure and fewer than 5 savings accounts. Business checking: a $500 personal checking balance and at most 6 accounts. Business savings: a 30-day, $2,500 business checking relationship and fewer than 4 savings accounts.

## Products with documented rules

- [Dark Green Account](product-chk-dark-green.md) — Student
- [Gold Years Account](product-chk-gold-years.md) — Senior
- [Light Green Account](product-chk-light-green.md) — Teen
- [Diamond Elite Savings Account](product-sav-diamond-elite.md) — Invitation
- [Business Bronze Saver](product-bsav-bronze-saver.md) — Entry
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

## Procedures

- [Open a personal checking account](procedure-open-personal-checking.md)
- [Open a personal savings account](procedure-open-personal-savings.md)
- [Open a business checking account](procedure-open-business-checking.md)
- [Open a business savings account](procedure-open-business-savings.md)
- [Apply business-product recommendation priorities](procedure-recommendation-priorities.md)

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
