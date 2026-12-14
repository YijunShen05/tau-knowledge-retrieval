---
{"id": "procedure-file-debit-card-dispute", "title": "File a debit card dispute", "type": "procedure", "aliases": ["Personal debit card transactions"]}
---

# File a debit card dispute

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Personal debit card transactions

**Question this procedure answers:** Is this debit dispute eligible, what liability applies, and is provisional credit required?

Debit disputes follow Regulation E. File the earliest duplicate, apply the liability window, check the per-account open-dispute cap, and decide provisional credit separately from dispute eligibility.

## Steps

1. Tell the customer the liability window based on when they noticed and reported the issue: $50 within 2 business days, $500 within 60 days, unlimited after 60 days.
2. Confirm the transaction is at least $1.00, no more than 60 days old, linked to an OPEN checking account, and within the tier’s open-dispute cap (2/3/4/5 for Entry/Mid/Premium/Elite, counted per account).
3. Choose the dispute category; when fraud is suspected use card_present_fraud or card_not_present_fraud, not unauthorized_transaction.
4. For an ATM dispute, establish whether the ATM is Rho-Bank or third party; a cash discrepancy over $200 requires the signed affidavit within 10 business days.
5. Decide provisional credit separately: required for the listed categories with timely reporting, a written statement and an OPEN account; due in 10 business days (20 for accounts under 30 days).
6. File the dispute with file_debit_card_transaction_dispute_6281, then perform the card action using the most severe action across all disputes on the card.

## Conditions

- Verified customer; transaction at least $1.00 and at most 60 days old; OPEN checking account; open-dispute cap respected.

## Exceptions and limits

- Provisional credit is not required for goods/services not received, recurring charge after cancellation, ATM deposit not credited, incorrect amount, a non-fraud dispute without merchant contact, a voluntarily shared PIN, or a card-not-present dispute on an account under 30 days.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Debit dispute liability windows | Regulation E liability: report within 2 business days of the statement, maximum $50; within 60 days, maximum $500; after 60 days, unlimited liability and the customer may not recover funds. | Debit card disputes | [D031 §1](../sources/D031.html#s1) | `KU-POL-019` |
| Debit dispute filing limits | A debit dispute requires a verified customer, at least $1.00, a transaction no more than 60 days old, an OPEN checking account, and no more than the tier’s maximum open disputes: Entry 2, Mid 3, Premium 4, Elite 5, counted per account. | Debit card disputes | [D031 §1](../sources/D031.html#s1) | `KU-POL-020` |
| Debit provisional credit conditions | Provisional credit is required when the customer reports within 60 days, the category is unauthorized_transaction, card_present_fraud, card_not_present_fraud, atm_cash_discrepancy or duplicate_charge, a written statement is provided, and the account is OPEN without holds. It is due within 10 business days (20 for accounts under 30 days). | Debit card disputes | [D032 §1](../sources/D032.html#s1) | `KU-POL-021` |
| Debit provisional credit not required | Provisional credit is not required for goods_services_not_received, recurring_charge_after_cancellation, atm_deposit_not_credited, incorrect_amount, when a non-fraud dispute did not contact the merchant, when the PIN was shared voluntarily, or for a card-not-present dispute on an account under 30 days. It may still be offered at discretion. | Debit card disputes | [D032 §1](../sources/D032.html#s1) | `KU-POL-022` |
| Debit investigation timelines | With provisional credit the bank has 45 business days to investigate, extended to 90 days for international transactions, POS transactions outside the US, or new accounts. | Debit card disputes | [D032 §1](../sources/D032.html#s1) | `KU-POL-023` |
| ATM dispute affidavit | For an ATM cash-discrepancy dispute over $200 the customer must sign an Electronic Fund Transfer Error Resolution Affidavit, emailed to the registered address, with 10 business days to return it; failure may deny the claim. | ATM cash disputes | [D033 §1](../sources/D033.html#s1) | `KU-POL-024` |
| Recurring-payment block | A recurring block stops ALL recurring/subscription payments on a debit card, not one merchant, takes effect within 24 hours, does not cancel merchant subscriptions, and stays until removed. One-time purchases are unaffected. | Debit card recurring charges | [D034 §1](../sources/D034.html#s1) | `KU-POL-025` |
| Regulation E investigation duties | Regulation E requires a prompt investigation (typically 10 business days), results within 3 business days of completion, correction within 1 business day of a determination, and written notice before a provisional credit is reversed. | Debit card consumer protections | [D037 §6](../sources/D037.html#s6) | `KU-POL-026` |

## Source articles

- [Internal: Filing a Debit Card Transaction Dispute](../sources/D031.html#s1) — D031
- [Internal: Debit Card Provisional Credit Guidelines](../sources/D032.html#s1) — D032
- [Internal: ATM Dispute Special Procedures](../sources/D033.html#s1) — D033
- [Internal: Recurring Payment Disputes vs. Stop Future Payments](../sources/D034.html#s1) — D034
- [Internal: Checking Debit Card Dispute Status](../sources/D035.html#s1) — D035
- [What To Do If You Notice an Unauthorized Debit Card Transaction](../sources/D036.html#s1) — D036
- [Understanding Regulation E: Your Debit Card Consumer Protections](../sources/D037.html#s1) — D037

## Notes

- The investigation timeline extends to 45 business days with provisional credit and to 90 days for international, non-US POS or new-account cases.

## Audit

- Source review: `audit/summary.md`.
