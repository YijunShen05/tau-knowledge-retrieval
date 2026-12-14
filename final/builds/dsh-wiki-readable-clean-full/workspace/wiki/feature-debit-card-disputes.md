---
{"id": "feature-debit-card-disputes", "title": "Debit card disputes and Regulation E", "type": "feature", "aliases": []}
---

# Debit card disputes and Regulation E

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** How is an unauthorized debit card transaction disputed?

Liability windows, filing limits, provisional credit and ATM-specific evidence.

**Ask first:** When did the customer notice the transaction, was the card in their possession, and was the transaction at an ATM?

## How to choose

- Liability, dispute eligibility and provisional credit are three different tests. A customer can have a valid dispute but not qualify for provisional credit.
- Debit disputes follow Regulation E; credit card disputes follow the card dispute rules. Do not apply the $50/$500 liability schedule to credit cards.
- ATM cash discrepancies have their own evidence and affidavit rules; the ATM owner (Rho vs third party) changes the timeline.

## Rules by product family

This is a cross-product procedure rather than a product-specific value. The registered rules are listed under Cross-product rules and exceptions below; the products this feature applies to are listed separately at the end.

## Cross-product rules and exceptions

- **Debit dispute liability windows.** Regulation E liability: report within 2 business days of the statement, maximum $50; within 60 days, maximum $500; after 60 days, unlimited liability and the customer may not recover funds. Applies to: Debit card disputes. ([D031 §1](../sources/D031.html#s1); `KU-POL-019`)
- **Debit dispute filing limits.** A debit dispute requires a verified customer, at least $1.00, a transaction no more than 60 days old, an OPEN checking account, and no more than the tier’s maximum open disputes: Entry 2, Mid 3, Premium 4, Elite 5, counted per account. Applies to: Debit card disputes. ([D031 §1](../sources/D031.html#s1); `KU-POL-020`)
- **Debit provisional credit conditions.** Provisional credit is required when the customer reports within 60 days, the category is unauthorized_transaction, card_present_fraud, card_not_present_fraud, atm_cash_discrepancy or duplicate_charge, a written statement is provided, and the account is OPEN without holds. It is due within 10 business days (20 for accounts under 30 days). Applies to: Debit card disputes. ([D032 §1](../sources/D032.html#s1); `KU-POL-021`)
- **Debit provisional credit not required.** Provisional credit is not required for goods_services_not_received, recurring_charge_after_cancellation, atm_deposit_not_credited, incorrect_amount, when a non-fraud dispute did not contact the merchant, when the PIN was shared voluntarily, or for a card-not-present dispute on an account under 30 days. It may still be offered at discretion. Applies to: Debit card disputes. ([D032 §1](../sources/D032.html#s1); `KU-POL-022`)
- **Debit investigation timelines.** With provisional credit the bank has 45 business days to investigate, extended to 90 days for international transactions, POS transactions outside the US, or new accounts. Applies to: Debit card disputes. ([D032 §1](../sources/D032.html#s1); `KU-POL-023`)
- **ATM dispute affidavit.** For an ATM cash-discrepancy dispute over $200 the customer must sign an Electronic Fund Transfer Error Resolution Affidavit, emailed to the registered address, with 10 business days to return it; failure may deny the claim. Applies to: ATM cash disputes. ([D033 §1](../sources/D033.html#s1); `KU-POL-024`)
- **Recurring-payment block.** A recurring block stops ALL recurring/subscription payments on a debit card, not one merchant, takes effect within 24 hours, does not cancel merchant subscriptions, and stays until removed. One-time purchases are unaffected. Applies to: Debit card recurring charges. ([D034 §1](../sources/D034.html#s1); `KU-POL-025`)
- **Regulation E investigation duties.** Regulation E requires a prompt investigation (typically 10 business days), results within 3 business days of completion, correction within 1 business day of a determination, and written notice before a provisional credit is reversed. Applies to: Debit card consumer protections. ([D037 §6](../sources/D037.html#s6); `KU-POL-026`)

## Where this feature applies

These links establish scope, not a product-specific rule. The operative rule is above or in the linked procedure.

- [Blue Account](product-chk-blue.md) — Mid
- [Bluest Account](product-chk-bluest.md) — Elite
- [Dark Green Account](product-chk-dark-green.md) — Student
- [Evergreen Account](product-chk-evergreen.md) — Premium
- [Gold Years Account](product-chk-gold-years.md) — Senior
- [Green Account (checking)](product-chk-green.md) — Mid
- [Green Fee-Free Account](product-chk-green-fee-free.md) — Entry
- [Light Blue Account](product-chk-light-blue.md) — Entry
- [Light Green Account](product-chk-light-green.md) — Teen
- [Purple Account](product-chk-purple.md) — Travel

## Procedures

- [File a debit card dispute](procedure-file-debit-card-dispute.md)

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
