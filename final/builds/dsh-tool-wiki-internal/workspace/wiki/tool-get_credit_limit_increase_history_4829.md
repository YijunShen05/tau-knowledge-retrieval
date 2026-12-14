# tool: get_credit_limit_increase_history_4829

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** read-only lookup · **Exact interface:** `get_credit_limit_increase_history_4829(credit_card_account_id)`

## Use
Check whether a CLI request exists within the tier's cooldown period. If so, deny the new request and tell the customer when they can submit again ([D460 §Step 2](../sources/D460.html#s5)).

## Argument
| Argument | Required | Value |
|---|---|---|
| `credit_card_account_id` | Yes | Account to check. |

Source: [D460 §Tool Arguments: get_credit_limit_increase_history_4829](../sources/D460.html#s6).

## Context
Part of [tool-operation-credit-limit-increase](tool-operation-credit-limit-increase.md). D460 does not state the actual cooldown length by tier; only that the tool is used to check it.

## Evidence
- [D460 §Step 2](../sources/D460.html#s5)
- [D460 §Tool Arguments](../sources/D460.html#s6)
