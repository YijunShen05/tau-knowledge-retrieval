---
{"id": "feature-debit-cards", "title": "Debit cards: ordering, activating and controls", "type": "feature", "aliases": []}
---

# Debit cards: ordering, activating and controls

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** How do I order, activate, freeze or replace a debit card?

Eligibility, delivery, design fees, activation, freeze, PIN and replacement limits.

**Ask first:** Is the card being ordered, activated, frozen, PIN-reset or replaced, and what is its current status?

## How to choose

- Ordering, activating, freezing, changing the PIN and replacing a card are separate procedures with separate eligibility tests.
- Replacement limits are rolling: debit cards use a 12-month window by tier, credit cards use a 60-day window by tier.
- A freeze is reversible; a close is permanent. Lost/stolen/fraud closures bypass the debit card’s 14-day minimum age.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Personal checking accounts](domain-personal-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Blue Account](product-chk-blue.md) | Debit card purchase limit | $3,000 per day. | Blue Account | Rule | [D337 §3](../sources/D337.html#s3) | `KU-CHK-BLUE-09` |
| [Bluest Account](product-chk-bluest.md) | Card and ATM limits | Debit card purchases up to $15,000 per day; ATM withdrawals up to $1,500 per day. | Bluest Account | Rule | [D349 §4](../sources/D349.html#s4) | `KU-CHK-BLUEST-07` |

## Cross-product rules and exceptions

- **Debit card ordering.** A debit card can be ordered only for an OPEN checking account at least 3 business days old, with at least $25, no more than one active card on the account, no pending card order, a valid US address and a verified customer at least 18. Applies to: Debit card applicants. ([D023 §1](../sources/D023.html#s1); `KU-POL-009`)
- **Debit card delivery fees.** Standard delivery is free (7–10 business days), expedited is $15 (3–5 business days) and rush is $35 (1–2 business days); fees are deducted from the linked checking account and vary by account tier. Applies to: Debit card orders. ([D023 §1](../sources/D023.html#s1); `KU-POL-010`)
- **Debit card design fees.** Classic design is free, premium metallic is $10 and a custom uploaded image is $25, subject to approval; design fees vary by account tier. Applies to: Debit card orders. ([D023 §1](../sources/D023.html#s1); `KU-POL-011`)
- **Debit card activation.** The activation tool depends on issue_reason: new cards use activate_debit_card_8291, lost/stolen/fraud replacements use 8292, and expired/damaged/upgrade/bank-reissued cards use 8293. A wrong tool errors out. Applies to: Debit card activation. ([D024 §2](../sources/D024.html#s2); `KU-POL-012`)
- **Debit card freeze and unfreeze.** A card can be frozen only while ACTIVE; freezing declines new transactions and recurring payments, but pending authorizations may still post. Unfreezing requires the card to be FROZEN and the linked checking account OPEN. ATM access continues if the customer has the PIN unless an ATM block is also enabled. Applies to: Debit card controls. ([D026 §5](../sources/D026.html#s5); `KU-POL-013`)
- **Debit card PIN rules.** A PIN must be exactly 4 digits, non-sequential, not all the same digit, and not the customer’s birth year or birth month/day. PIN changes take effect immediately; three wrong current-PIN entries temporarily lock the card. Applies to: Debit card PIN management. ([D027 §4](../sources/D027.html#s4); `KU-POL-014`)
- **Debit replacement limits by tier.** Replacement cards per rolling 12 months: Entry 2, Mid 3, Premium 5, Elite unlimited. Entry has a 48-hour wait after card closure; Mid and Premium can order immediately; Elite ships same business day before 2pm EST. Excess replacements cost $25 (Entry) or $15 (Mid); Premium must wait and has no fee option. Applies to: Debit card replacements. ([D029 §1](../sources/D029.html#s1); `KU-POL-015`)
- **Debit replacement shipping and design fees by tier.** Shipping: Entry standard only $0; Mid standard $0 or expedited $15; Premium expedited $0 and rush $35; Elite all $0. Design: Premium and Elite metallic $0; Premium custom $15; Elite custom $0; Entry/Mid custom $25. Applies to: Debit card replacements. ([D029 §1](../sources/D029.html#s1); `KU-POL-016`)
- **Lost or stolen debit card cross-product check.** When a debit card is reported lost or stolen, the agent must complete the freeze/close, check whether the customer has Rho-Bank credit cards, offer a replacement credit card as a precaution, and note a declined offer. Applies to: Debit card loss reporting. ([D030 §2](../sources/D030.html#s2); `KU-POL-017`)
- **Temporary debit limit increase.** A temporary ATM or purchase limit increase requires an OPEN checking account at least 60 days old, no overdraft fees in the last 30 days, and an ACTIVE card. The new limit cannot exceed 150% of the current limit, lasts 24 hours, and is available once per 24 hours. Applies to: Debit card limit requests. ([D039 §1](../sources/D039.html#s1); `KU-POL-018`)

## Unresolved differences

- Debit replacement limits use a rolling 12-month window; credit card replacement limits use a 60-day window. The two are not interchangeable.

## Products with documented rules

- [Blue Account](product-chk-blue.md) — Mid
- [Bluest Account](product-chk-bluest.md) — Elite

## Where this feature applies

These links establish scope, not a product-specific rule. The operative rule is above or in the linked procedure.

- [Dark Green Account](product-chk-dark-green.md) — Student
- [Evergreen Account](product-chk-evergreen.md) — Premium
- [Gold Years Account](product-chk-gold-years.md) — Senior
- [Green Account (checking)](product-chk-green.md) — Mid
- [Green Fee-Free Account](product-chk-green-fee-free.md) — Entry
- [Light Blue Account](product-chk-light-blue.md) — Entry
- [Light Green Account](product-chk-light-green.md) — Teen
- [Purple Account](product-chk-purple.md) — Travel
- [Beige Business Checking](product-bchk-beige.md) — Enterprise
- [Cobalt Blue Business Checking](product-bchk-cobalt-blue.md) — Premium
- [Hunter Green Business Checking](product-bchk-hunter-green.md) — Eco
- [Lime Green Business Checking](product-bchk-lime-green.md) — Premium
- [Navy Blue Business Checking](product-bchk-navy-blue.md) — Entry
- [Sky Blue Business Checking](product-bchk-sky-blue.md) — Startup
- [True Blue Business Checking](product-bchk-true-blue.md) — Premium
- [World Blue Business Checking](product-bchk-world-blue.md) — International

## Procedures

- [Order, activate, freeze or replace a debit card](procedure-order-and-activate-debit-card.md)

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
