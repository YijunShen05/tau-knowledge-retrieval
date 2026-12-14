# Debit card disputes and transaction controls

**Scope:** debit transaction disputes, provisional credit, ATM-specific disputes, recurring charges, dispute status, transaction evidence, and card actions that follow a dispute.

## Workflow
1. Gather the transaction with [get_bank_account_transactions_9173](tool-get_bank_account_transactions_9173.md).
2. Determine liability and provisional-credit eligibility before filing:
   - [tool-operation-debit-provisional-credit](tool-operation-debit-provisional-credit.md) — Regulation E conditions, timelines and liability offset.
   - [tool-operation-atm-dispute](tool-operation-atm-dispute.md) — Rho-Bank vs third-party ATM, journal/images, affidavit.
   - [tool-operation-recurring-payments](tool-operation-recurring-payments.md) — dispute past charges vs block future charges.
3. File with [file_debit_card_transaction_dispute_6281](tool-file_debit_card_transaction_dispute_6281.md). The tool records `card_action` metadata only; perform the card action separately.
4. Perform any required card action:
   - [freeze_debit_card_3892](tool-freeze_debit_card_3892.md)
   - [close_debit_card_4721](tool-close_debit_card_4721.md)
   - [order_debit_card_5739](tool-order_debit_card_5739.md) for a replacement.
5. Check progress with [get_debit_dispute_status_7483](tool-get_debit_dispute_status_7483.md).

## Other controls
- [get_atm_deposit_images_8473](tool-get_atm_deposit_images_8473.md) — read-only ATM deposit image retrieval.
- [set_debit_card_recurring_block_7382](tool-set_debit_card_recurring_block_7382.md) — block **all** future recurring charges on a card; it does not cancel merchant subscriptions.

## Evidence
- [D031](../sources/D031.html#s1)
- [D032](../sources/D032.html#s1)
- [D033](../sources/D033.html#s1)
- [D034](../sources/D034.html#s1)
