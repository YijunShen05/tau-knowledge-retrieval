# tool: approve_credit_limit_increase_5847

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** write (approves and applies the increase) · **Exact interface:** `approve_credit_limit_increase_5847(credit_card_account_id, user_id, new_credit_limit)`

## When
Only after **all** eligibility checks pass and the requested amount is within limits ([D460 §Step 4](../sources/D460.html#s8)).

## Arguments
| Argument | Required | Value |
|---|---|---|
| `credit_card_account_id` | Yes | Credit card account ID. |
| `user_id` | Yes | Customer's unique identifier. |
| `new_credit_limit` | Yes (float) | The new **total** credit limit to set. |

Source: [D460 §Tool Arguments: approve_credit_limit_increase_5847](../sources/D460.html#s9).

## Follow-up
Communicate approval and confirm the new limit ([D460 §Step 5](../sources/D460.html#s11)).

## Evidence
- [D460 §Step 4](../sources/D460.html#s8)
- [D460 §Tool Arguments](../sources/D460.html#s9)
