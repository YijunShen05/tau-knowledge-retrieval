# tool: close_debit_card_4721

**Category:** [Debit cards](tool-category-debit-cards.md) · **Type:** write (permanent card closure) · **Exact interface:** `close_debit_card_4721(card_id, reason)`

## Reasons
`lost`, `stolen`, `fraud_suspected`, `damaged`, `no_longer_needed`, `account_closing` ([D025 §Closing Steps](../sources/D025.html#s4)). These cover lost, stolen, suspected fraud/unauthorized transactions, damaged card, no longer needing the card, and closing the linked checking account ([D025 §Reasons for Closing a Debit Card](../sources/D025.html#s2)).

## Requirements
1. Customer verified.
2. Customer owns the card (`user_id` matches).
3. Card is `ACTIVE` or `PENDING`.
4. No pending/processing transactions. If any exist, the customer must wait for them to settle.
5. No pending refunds. If any exist, the customer must wait 3–5 business days for processing **or** acknowledge in writing that refunds will be credited to the linked checking account.
6. Card active at least **14 days**, calculated from `date_issued`. If newer, cannot close; provide the earliest eligible date.

Source: [D025 §Requirements](../sources/D025.html#s3).

## Exception
For `lost`, `stolen` or `fraud_suspected`, the minimum 14-day card age is **bypassed** for security. Pending transactions will still be processed ([D025 §Closing Steps](../sources/D025.html#s4)).

## Procedure
1. Verify identity.
2. Ask for and select the reason.
3. Check eligibility; if any requirement fails, explain and do not close.
4. For lost/stolen/fraud:
   - Inform the customer pending transactions still process.
   - Ask whether to order a replacement immediately.
   - If fraud is suspected, advise reviewing recent transactions and filing disputes.
5. Call `close_debit_card_4721` with `card_id` and `reason`.
6. Confirm the card is permanently deactivated and cannot be reactivated; recurring payments need new payment information; a new card can be ordered through the standard process.

Source: [D025 §Closing Steps](../sources/D025.html#s4).

## Important notes
- Lost/stolen cards close immediately with no cooling-off period.
- Fraud closures: recommend changing the online banking password.
- If the linked checking account is closing, all associated debit cards must be closed first.
- Closed cards cannot be reopened.
- Refunds to a closed card are credited to the linked checking account.

Source: [D025 §Important Notes](../sources/D025.html#s5).

## Cross-links
- [order_debit_card_5739](tool-order_debit_card_5739.md) — replacement.
- [file_debit_card_transaction_dispute_6281](tool-file_debit_card_transaction_dispute_6281.md) — unauthorized charges.
- [tool-operation-lost-stolen-cross-product](tool-operation-lost-stolen-cross-product.md) — credit-card check.

## Evidence
- [D025 §Requirements](../sources/D025.html#s3)
- [D025 §Closing Steps](../sources/D025.html#s4)
