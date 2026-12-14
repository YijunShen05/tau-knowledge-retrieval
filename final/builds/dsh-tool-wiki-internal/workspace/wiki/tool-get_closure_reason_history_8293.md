# tool: get_closure_reason_history_8293

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** read-only lookup · **Exact interface:** `get_closure_reason_history_8293(credit_card_account_id)`

## Use
Determine whether this specific credit card account has any closure-reason records within the past year, for retention-abuse prevention ([D456 §Step 2](../sources/D456.html#s2)).

## Argument
| Argument | Required | Value |
|---|---|---|
| `credit_card_account_id` | Yes | The credit card account the customer wants to close. |

Source: [D456 §Step 2](../sources/D456.html#s2).

## Decision
- If records exist within the past year: skip retention offers and proceed directly to closure.
- If no records: continue the retention workflow.

Source: [D456 §Step 2](../sources/D456.html#s2). See [tool-operation-credit-card-retention](tool-operation-credit-card-retention.md).

## Evidence
- [D456 §Step 2](../sources/D456.html#s2)
