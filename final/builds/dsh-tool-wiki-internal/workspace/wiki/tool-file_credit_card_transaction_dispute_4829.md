# tool: file_credit_card_transaction_dispute_4829

**Category:** [Credit card disputes](tool-category-credit-disputes.md) · **Type:** discoverable write (files a dispute) · **Exact interface:** `file_credit_card_transaction_dispute_4829` called through [call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md) with a JSON string of arguments.

## Handling
1. Unlock with [unlock_discoverable_agent_tool](tool-unlock_discoverable_agent_tool.md).
2. Call via [call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md) with the tool name and a JSON string containing all required arguments.

Source: [D481 §Process Summary](../sources/D481.html#s1).

## Arguments (all required unless marked)
| # | Argument | Value |
|---|---|---|
| 1 | `transaction_id` | ID of the disputed transaction. |
| 2 | `card_action` | `'keep_active'` or `'cancel_and_reissue'`. Use `cancel_and_reissue` when the card is being cancelled/reissued, including a replacement already ordered via `order_replacement_credit_card_7291`. |
| 3 | `card_last_4_digits` | Last 4 digits of the card under which the transaction occurred. |
| 4 | `full_name` | Customer's full name. |
| 5 | `user_id` | Rho-Bank user ID. |
| 6 | `phone` | Registered phone number. |
| 7 | `email` | Registered email. |
| 8 | `address` | Registered home address. |
| 9 | `contacted_merchant` | Boolean. |
| 10 | `purchase_date` | MM/DD/YYYY. |
| 11 | `issue_noticed_date` | MM/DD/YYYY. |
| 12 | `dispute_reason` | Exact enum — see below. |
| 13 | `resolution_requested` | `'full_refund'`, `'partial_refund'`, `'reversal_of_charge'`. |
| 14 | `partial_refund_amount` | Number; required only when `resolution_requested = 'partial_refund'`. |
| 15 | `eligible_for_provisional_credit` | Boolean, determined from [tool-operation-credit-card-provisional-credit](tool-operation-credit-card-provisional-credit.md). |

Source: [D481 §Tool Arguments](../sources/D481.html#s2).

## `dispute_reason` values
`unauthorized_fraudulent_charge`, `duplicate_charge`, `incorrect_amount`, `goods_services_not_received`, `goods_services_not_as_described`, `canceled_subscription_still_charging`, `refund_never_processed`.

## Follow-up
- If `cancel_and_reissue`, process the replacement with [order_replacement_credit_card_7291](tool-order_replacement_credit_card_7291.md).
- Review prior dispute activity with [get_user_dispute_history_7291](tool-get_user_dispute_history_7291.md).
- The source does not state this tool's return fields; confirm the dispute through the dispute-history tool.

## Evidence
- [D481 §Process Summary](../sources/D481.html#s1)
- [D481 §Tool Arguments](../sources/D481.html#s2)
- [D482](../sources/D482.html#s2)
