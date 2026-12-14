# tool: get_payment_history_6183

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** read-only lookup · **Exact interface:** `get_payment_history_6183(credit_card_account_id, months)`

## Use
Verify a customer's payment history for a credit-limit-increase request ([D459 §Payment History Requirements](../sources/D459.html#s2)).

## Arguments
| Argument | Required | Value |
|---|---|---|
| `credit_card_account_id` | Yes | Credit card account to check. |
| `months` | Yes (integer) | Number of months to retrieve; use the tier-appropriate value. |

Source: [D459 §Tool Arguments](../sources/D459.html#s3).

## Tier requirement
| Tier | Consecutive on-time months |
|---|---|
| Entry | 6 |
| Mid | 3 |
| Premium | 3 |

Source: [D459 §Payment History Requirements](../sources/D459.html#s2).

## Context
This is part of [tool-operation-credit-limit-increase](tool-operation-credit-limit-increase.md). D460's Step 3 section is empty, so this article supplies the payment-history requirement.

## Evidence
- [D459 §Payment History Requirements](../sources/D459.html#s2)
- [D459 §Tool Arguments](../sources/D459.html#s3)
