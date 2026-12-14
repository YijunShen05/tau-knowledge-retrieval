# tool: set_debit_card_recurring_block_7382

**Category:** [Debit card disputes](tool-category-debit-disputes.md) · **Type:** write (blocks/unblocks future recurring charges) · **Exact interface:** `set_debit_card_recurring_block_7382(card_id, block_recurring)`

## Use
To **prevent future** recurring/subscription charges on a debit card. This is not a dispute process and does not recover past charges ([D034](../sources/D034.html#s1)).

## Arguments
| Argument | Value |
|---|---|
| `card_id` | Debit card ID. |
| `block_recurring` | `true` to block; `false` to unblock. |

Source: [D034](../sources/D034.html#s1).

## Procedure
1. Verify customer identity.
2. Explain that the block applies to **all** recurring/subscription payments on the card, not one merchant.
3. Call the tool.
4. Tell the customer:
   - Effect within 24 hours.
   - One-time purchases are unaffected.
   - The block does **not** cancel merchant subscriptions; contact merchants directly.
   - The block remains until the customer requests removal.

Source: [D034](../sources/D034.html#s1).

## Past charges
For charges that already occurred (cancelled but still charged, never authorized, or wrong amount), file a dispute with `dispute_category = 'recurring_charge_after_cancellation'` using [file_debit_card_transaction_dispute_6281](tool-file_debit_card_transaction_dispute_6281.md). If both past and future relief are needed, dispute first, then block ([D034](../sources/D034.html#s1)).

## Merchant-specific request
If only one merchant should be blocked, advise cancelling directly with that merchant; this tool is card-wide ([D034](../sources/D034.html#s1)).

## Evidence
- [D034](../sources/D034.html#s1)
