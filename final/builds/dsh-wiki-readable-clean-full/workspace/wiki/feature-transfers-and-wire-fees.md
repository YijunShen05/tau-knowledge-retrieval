---
{"id": "feature-transfers-and-wire-fees", "title": "Transfers, ACH and wires", "type": "feature", "aliases": []}
---

# Transfers, ACH and wires

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** How fast can money move, and what does the rail cost?

Internal, external, same-day ACH, domestic and international wire rules and fees.

**Ask first:** Is this an internal transfer, external ACH, same-day ACH, domestic wire or international wire, and how fast must it arrive?

## How to choose

- Choose the rail first: internal transfer (usually free and instant), external ACH (1–2 business days), same-day ACH (fee varies), domestic wire, or international wire.
- Wire fees are per transfer; incoming wire allowances reset monthly on most business accounts. Some products waive domestic wires entirely.
- Several articles render a fee as “Yes” or omit the unit. Those values are preserved as ambiguous rather than converted to a number.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Personal checking accounts](domain-personal-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Blue Account](product-chk-blue.md) | Incoming domestic wire fee | $12.50 per incoming domestic wire. | Blue Account | Rule | [D338 §4](../sources/D338.html#s4) | `KU-CHK-BLUE-08` |
| [Bluest Account](product-chk-bluest.md) | Wire transfers | 10 complimentary outbound domestic wires per month; incoming domestic wires are $0.00; outbound international wires are $12.50 each. | Bluest Account | Rule | [D348 §1](../sources/D348.html#s1) | `KU-CHK-BLUEST-05` |
| [Purple Account](product-chk-purple.md) | Foreign exchange and transfers | 0% foreign transaction fee; currency conversions use the interbank rate plus a 0.5% markup; incoming domestic wires are $0.00; EveryonePay up to $5,000 per day. | Purple Account | Rule | [D434 §1](../sources/D434.html#s1) | `KU-CHK-PURPLE-03` |

### [Personal savings accounts](domain-personal-savings.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Bronze Savings Account](product-sav-bronze.md) | Outbound transfer limit | $2,500 per day to external banks. | Bronze Savings Account | Rule | [D617 §2](../sources/D617.html#s2) | `KU-SAV-BRONZE-06` |
| [Diamond Elite Savings Account](product-sav-diamond-elite.md) | Transfers and wires | No monthly withdrawal cap; all wire transfer fees are waived; mobile deposits up to $100,000 per day and outbound transfers up to $500,000 per day. | Diamond Elite Savings Account | Conflicting | [D621 §4](../sources/D621.html#s4) | `KU-SAV-DIAMOND-ELITE-04` |
| [Gold Savings Account](product-sav-gold.md) | Outbound transfer limit | $25,000 per day to external banks; the source states transfer fees as “Yes” without an amount. | Gold Savings Account | Conflicting | [D640 §3](../sources/D640.html#s3) | `KU-SAV-GOLD-04` |
| [Gold Plus Savings Account](product-sav-gold-plus.md) | Outbound transfer limit and fees | $50,000 per day; transfer fees for this tier are waived. | Gold Plus Savings Account | Rule | [D651 §2](../sources/D651.html#s2) | `KU-SAV-GOLD-PLUS-05` |
| [Green Account (savings)](product-sav-green.md) | Outbound transfer limit | $5,000 per day. | Green Account (savings) | Rule | [D659 §2](../sources/D659.html#s2) | `KU-SAV-GREEN-05` |
| [Platinum Savings Account](product-sav-platinum.md) | Transfers and wires | No monthly withdrawal cap; outbound transfers up to $100,000 per day; domestic wire fees are waived; international wire fees receive a 38% discount. | Platinum Savings Account | Conflicting | [D664 §3](../sources/D664.html#s3) | `KU-SAV-PLATINUM-03` |
| [Platinum Plus Savings Account](product-sav-platinum-plus.md) | Transfers and wires | Outbound transfers up to $250,000 per day; wire transfer fees are waived. | Platinum Plus Savings Account | Conflicting | [D679 §3](../sources/D679.html#s3) | `KU-SAV-PLATINUM-PLUS-03` |
| [Silver Savings Account](product-sav-silver.md) | Outbound transfer limit | $5,000 per day. | Silver Savings Account | Rule | [D687 §2](../sources/D687.html#s2) | `KU-SAV-SILVER-04` |
| [Silver Plus Savings Account](product-sav-silver-plus.md) | Outbound transfer limit | $10,000 per day. | Silver Plus Savings Account | Rule | [D696 §2](../sources/D696.html#s2) | `KU-SAV-SILVER-PLUS-05` |

### [Business checking accounts](domain-business-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Beige Business Checking](product-bchk-beige.md) | Wires and deposits | Domestic wire fee $0.00; 50 incoming domestic wires included per month; mobile check deposit up to $100,000 per day. | Beige Business Checking | Rule | [D056 §1](../sources/D056.html#s1) | `KU-BCHK-BEIGE-05` |
| [Cobalt Blue Business Checking](product-bchk-cobalt-blue.md) | ACH and wires | Standard and same-day ACH are $0.00; outgoing domestic wires $20.00; 5 free incoming domestic wires per month. | Cobalt Blue Business Checking | Rule | [D064 §2](../sources/D064.html#s2) | `KU-BCHK-COBALT-BLUE-06` |
| [Hunter Green Business Checking](product-bchk-hunter-green.md) | Wires and deposits | Outgoing domestic wires $15.00; 5 free incoming domestic wires per month; mobile deposit $10,000 per day. | Hunter Green Business Checking | Rule | [D076 §2](../sources/D076.html#s2) | `KU-BCHK-HUNTER-GREEN-06` |
| [Lime Green Business Checking](product-bchk-lime-green.md) | Wires and transfer limits | Domestic outgoing wire $10.00; international outgoing wire $25.00; 10 free incoming domestic wires per month; daily transaction capacity $100,000. | Lime Green Business Checking | Rule | [D083 §1](../sources/D083.html#s1) | `KU-BCHK-LIME-GREEN-04` |
| [Navy Blue Business Checking](product-bchk-navy-blue.md) | Wires and ACH | Outgoing domestic wire $15.00; 5 free incoming domestic wires per month; same-day ACH $5.00; standard ACH $0.00; daily digital transfer limit $25,000. | Navy Blue Business Checking | Rule | [D090 §2](../sources/D090.html#s2) | `KU-BCHK-NAVY-BLUE-04` |
| [Sky Blue Business Checking](product-bchk-sky-blue.md) | Wires and deposits | Domestic wire fee $15.00; 5 free incoming domestic wires per month; mobile deposit $25,000 per day. | Sky Blue Business Checking | Rule | [D101 §3](../sources/D101.html#s3) | `KU-BCHK-SKY-BLUE-05` |
| [True Blue Business Checking](product-bchk-true-blue.md) | Wires and ACH | 10 free outgoing and 15 free incoming domestic wires per month; $5.00 for each additional domestic wire; same-day ACH included at no extra fee. | True Blue Business Checking | Rule | [D112 §1](../sources/D112.html#s1) | `KU-BCHK-TRUE-BLUE-04` |
| [World Blue Business Checking](product-bchk-world-blue.md) | International payments and FX | SWIFT $15.00 each with 3 free per month; SEPA $5.00 each; FX conversions at a 1.5% markup with a $100 minimum. | World Blue Business Checking | Rule | [D121 §2](../sources/D121.html#s2) | `KU-BCHK-WORLD-BLUE-04` |

### [Business savings and treasury accounts](domain-business-savings.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Business Bronze Saver](product-bsav-bronze-saver.md) | Outbound transfer and wire | $5,000 per day by ACH; outgoing domestic wire $25. | Business Bronze Saver | Rule | [D219 §1](../sources/D219.html#s1) | `KU-BSAV-BRONZE-SAVER-05` |
| [Diamond Vault Account](product-bsav-diamond-vault.md) | Wires and transfers | All wire transfer fees are waived; mobile deposits up to $100,000 per day and outbound transfers up to $500,000 per day. | Diamond Vault Account | Rule | [D224 §1](../sources/D224.html#s1) | `KU-BSAV-DIAMOND-VAULT-03` |
| [Emerald Saver Account](product-bsav-emerald-saver.md) | Outbound transfer and wire | $15,000 per day in transfers; outgoing domestic wire $20. | Emerald Saver Account | Rule | [D234 §2](../sources/D234.html#s2) | `KU-BSAV-EMERALD-SAVER-07` |
| [Gold Plus Saver Account](product-bsav-gold-plus-saver.md) | Transfers and wires | $50,000 per day; outgoing domestic wire $10. | Gold Plus Saver Account | Rule | [D243 §2](../sources/D243.html#s2) | `KU-BSAV-GOLD-PLUS-SAVER-05` |
| [Gold Saver Account](product-bsav-gold-saver.md) | Outbound transfer and wire | $25,000 per day; outgoing domestic wire $15. | Gold Saver Account | Rule | [D251 §2](../sources/D251.html#s2) | `KU-BSAV-GOLD-SAVER-05` |
| [Platinum Reserve Account](product-bsav-platinum-reserve.md) | Transfers and wires | Outgoing domestic wire fee $0.00; mobile deposit $25,000 per day; outbound transfers $100,000 per day. | Platinum Reserve Account | Rule | [D269 §2](../sources/D269.html#s2) | `KU-BSAV-PLATINUM-RESERVE-03` |
| [Silver Plus Saver Account](product-bsav-silver-plus-saver.md) | Transfers and wires | $15,000 per day; outgoing domestic wire $15. | Silver Plus Saver Account | Rule | [D276 §3](../sources/D276.html#s3) | `KU-BSAV-SILVER-PLUS-SAVER-05` |
| [Silver Saver Account](product-bsav-silver-saver.md) | Outbound transfer and wire | $10,000 per day; outgoing domestic wire $20. | Silver Saver Account | Rule | [D285 §2](../sources/D285.html#s2) | `KU-BSAV-SILVER-SAVER-05` |

## Cross-product rules and exceptions

- **Internal transfer rules.** Transfers between a customer’s own Rho-Bank accounts are free and can be initiated instantly in digital banking. Both accounts must be open and in good standing, and the source must have sufficient funds. Applies to: Internal transfers. ([D022 §2](../sources/D022.html#s2); `KU-POL-031`)
- **Transaction history access.** Agents can retrieve all transactions for a checking or savings account through get_bank_account_transactions_9173, returned most recent first with posted or pending status and credit/debit amounts. Applies to: Account servicing. ([D018 §2](../sources/D018.html#s2); `KU-POL-033`)
- **Checking account credits.** Agents may credit a checking account only for a missing rebate or a fee mischarge, with the exact amount, one credit call per account per interaction and a 14-day cooldown. Multiple corrections on one account must be combined into a single credit. Applies to: Checking account adjustments. ([D017 §7](../sources/D017.html#s7); `KU-POL-034`)

## Unresolved differences

- Several articles render fees as “Yes” instead of an amount, and some transfer-limit lines omit the currency unit. Those values are not normalized here.

## Products with documented rules

- [Blue Account](product-chk-blue.md) — Mid
- [Bluest Account](product-chk-bluest.md) — Elite
- [Purple Account](product-chk-purple.md) — Travel
- [Bronze Savings Account](product-sav-bronze.md) — Entry
- [Diamond Elite Savings Account](product-sav-diamond-elite.md) — Invitation
- [Gold Savings Account](product-sav-gold.md) — Premium
- [Gold Plus Savings Account](product-sav-gold-plus.md) — Premium
- [Green Account (savings)](product-sav-green.md) — Eco
- [Platinum Savings Account](product-sav-platinum.md) — Elite
- [Platinum Plus Savings Account](product-sav-platinum-plus.md) — Elite
- [Silver Savings Account](product-sav-silver.md) — Mid
- [Silver Plus Savings Account](product-sav-silver-plus.md) — Mid
- [Beige Business Checking](product-bchk-beige.md) — Enterprise
- [Cobalt Blue Business Checking](product-bchk-cobalt-blue.md) — Premium
- [Hunter Green Business Checking](product-bchk-hunter-green.md) — Eco
- [Lime Green Business Checking](product-bchk-lime-green.md) — Premium
- [Navy Blue Business Checking](product-bchk-navy-blue.md) — Entry
- [Sky Blue Business Checking](product-bchk-sky-blue.md) — Startup
- [True Blue Business Checking](product-bchk-true-blue.md) — Premium
- [World Blue Business Checking](product-bchk-world-blue.md) — International
- [Business Bronze Saver](product-bsav-bronze-saver.md) — Entry
- [Diamond Vault Account](product-bsav-diamond-vault.md) — Invitation
- [Emerald Saver Account](product-bsav-emerald-saver.md) — Eco
- [Gold Plus Saver Account](product-bsav-gold-plus-saver.md) — Premium
- [Gold Saver Account](product-bsav-gold-saver.md) — Mid
- [Platinum Reserve Account](product-bsav-platinum-reserve.md) — Enterprise
- [Silver Plus Saver Account](product-bsav-silver-plus-saver.md) — Mid
- [Silver Saver Account](product-bsav-silver-saver.md) — Entry

## Procedures

- [Apply a checking or savings account credit](procedure-apply-account-credit.md)

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
