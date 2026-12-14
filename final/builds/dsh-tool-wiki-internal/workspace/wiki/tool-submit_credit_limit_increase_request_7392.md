# tool: submit_credit_limit_increase_request_7392

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** write (creates a CLI request record) · **Exact interface:** `submit_credit_limit_increase_request_7392(credit_card_account_id, user_id, requested_increase_amount)`

## When
After the customer confirms a valid amount within the tier limit and **before** eligibility checks. The source says submission must happen first because eligibility checks are internal and not exposed to customers ([D460 §Step 1](../sources/D460.html#s3)).

## Arguments
| Argument | Required | Value |
|---|---|---|
| `credit_card_account_id` | Yes | Credit card account ID. |
| `user_id` | Yes | Customer's unique identifier. |
| `requested_increase_amount` | Yes (integer) | Dollar amount of the **increase**, e.g., 1000 for a $1,000 increase. |

Source: [D460 §Tool Arguments](../sources/D460.html#s4).

## Precondition
Step 0: confirm the amount does not exceed the tier maximum (Entry 25%, Mid 50%, Premium 50% of current limit). Do not submit an over-limit request ([D460 §Step 0](../sources/D460.html#s2); [D459 §Maximum Credit Limit Increase Amounts](../sources/D459.html#s4)).

## Evidence
- [D460 §Step 1](../sources/D460.html#s3)
- [D460 §Tool Arguments](../sources/D460.html#s4)
