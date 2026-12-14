# Operation: recurring payment dispute vs future-payment block

**Operation type:** choose the right remedy. **Tools named:** [file_debit_card_transaction_dispute_6281](tool-file_debit_card_transaction_dispute_6281.md) for past charges; `set_debit_card_recurring_block_7382` for future charges ([D034](../sources/D034.html#s1)).

## Choose the remedy
| Need | Remedy |
|---|---|
| Past charge after cancellation, never authorized, or amount differs from agreement | File a dispute with `dispute_category = 'recurring_charge_after_cancellation'`. |
| Prevent future recurring/subscription charges on the card | Use [set_debit_card_recurring_block_7382](tool-set_debit_card_recurring_block_7382.md) with `block_recurring: true`. |
| Both | File the past-charge dispute first, then set the block. |

Source: [D034](../sources/D034.html#s1).

## Block behavior
1. Verify customer identity.
2. Explain that the block affects **all** recurring/subscription payments on the card, not one merchant.
3. Call [set_debit_card_recurring_block_7382](tool-set_debit_card_recurring_block_7382.md) with `card_id` and `block_recurring: true` to block or `false` to unblock.
4. Tell the customer:
   - Effect within 24 hours.
   - One-time purchases are unaffected.
   - The block does not cancel merchant subscriptions; the customer must still contact merchants.
   - The block remains until the customer requests removal.

Source: [D034](../sources/D034.html#s1).

## Merchant-specific request
If the customer only wants one merchant blocked, advise cancelling directly with that merchant; the tool is card-wide ([D034](../sources/D034.html#s1)).

## Evidence
- [D034](../sources/D034.html#s1)
