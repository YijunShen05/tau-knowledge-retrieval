# tool: deny_credit_limit_increase_5848

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** write (records a denial) · **Exact interface:** `deny_credit_limit_increase_5848(credit_card_account_id, user_id, denial_reason)`

## When
Use when any CLI requirement is not met ([D460 §Step 4](../sources/D460.html#s8)).

## Arguments
| Argument | Required | Value |
|---|---|---|
| `credit_card_account_id` | Yes | Credit card account ID. |
| `user_id` | Yes | Customer's unique identifier. |
| `denial_reason` | Yes | Exact enum — see below. |

Source: [D460 §Tool Arguments: deny_credit_limit_increase_5848](../sources/D460.html#s10).

## `denial_reason` values
`insufficient_account_age`, `cooldown_period_active`, `pending_disputes`, `pending_replacement_card`, `past_due_balance`, `high_utilization`, `insufficient_payment_history`, `requested_amount_exceeds_limit`, `other`.

Source: [D460 §Step 4](../sources/D460.html#s9).

## Follow-up
Communicate the denial reason and when the customer may reapply ([D460 §Step 5](../sources/D460.html#s11)).

## Evidence
- [D460 §Step 4](../sources/D460.html#s8)
- [D460 §Step 4](../sources/D460.html#s9)
- [D460 §Tool Arguments](../sources/D460.html#s10)
