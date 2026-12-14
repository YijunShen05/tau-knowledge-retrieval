# tool: close_credit_card_account_7834

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** write (closes a credit card account) · **Exact interface:** `close_credit_card_account_7834` with the arguments below.

## Eligibility — all
- Outstanding balance **$0.00**.
- No pending disputes (pending disputes allowed: No).
- Account age at least **60 days**.
- No pending replacement cards.

Source: [D455 §Closure Process](../sources/D455.html#s1).

## Arguments
| Argument | Value |
|---|---|
| `credit_card_account_id` | Unique credit card account ID; find it in the account profile or by looking up the customer's cards. |
| `user_id` | Unique customer ID; must match the authenticated user. |

Source: [D455 §Tool Arguments](../sources/D455.html#s2).

## Procedure
1. Verify identity using standard verification.
2. Confirm all eligibility requirements above.
3. Call `close_credit_card_account_7834`.
4. Tell the customer a confirmation email and final statement will arrive within several business days.

Source: [D455 §Closure Process](../sources/D455.html#s1); [D455 §Post-Closure Communication](../sources/D455.html#s3).

## Post-closure facts
- Unredeemed rewards can be redeemed for **45 days** after the closure request; then forfeited.
- If an annual fee posted recently, a full refund may apply if closure occurs within **37 days** of the fee charge.

Source: [D455 §Post-Closure Communication](../sources/D455.html#s3).

## Before closing
If the customer is retention-eligible, use [tool-operation-credit-card-retention](tool-operation-credit-card-retention.md) first. Verify no pending replacement with [get_pending_replacement_orders_5765](tool-get_pending_replacement_orders_5765.md) and no pending disputes with [get_user_dispute_history_7291](tool-get_user_dispute_history_7291.md) / [get_debit_dispute_status_7483](tool-get_debit_dispute_status_7483.md) as applicable.

## Evidence
- [D455 §Closure Process](../sources/D455.html#s1)
- [D455 §Tool Arguments](../sources/D455.html#s2)
- [D455 §Post-Closure Communication](../sources/D455.html#s3)
