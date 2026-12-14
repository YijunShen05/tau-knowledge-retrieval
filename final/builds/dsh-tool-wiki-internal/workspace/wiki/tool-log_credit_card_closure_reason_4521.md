# tool: log_credit_card_closure_reason_4521

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** write (logs the closure reason) · **Exact interface:** exactly the three arguments below.

## Use
Ask why the customer wants to close, then log it ([D456 §Step 3](../sources/D456.html#s3)).

## Arguments
| Argument | Required | Value |
|---|---|---|
| `credit_card_account_id` | Yes | Credit card account ID. |
| `user_id` | Yes | Customer's unique identifier. |
| `closure_reason` | Yes | Exact enum — see below. |

**Only these three arguments are accepted. Do not add additional parameters.** Source: [D456 §Step 3](../sources/D456.html#s3).

## `closure_reason` values
`annual_fee`, `not_using_card`, `found_better_card`, `unhappy_with_rewards`, `simplifying_finances`, `negative_experience`, `other`.

## Cross-links
- [tool-operation-credit-card-retention](tool-operation-credit-card-retention.md) — what to do with each reason.
- [close_credit_card_account_7834](tool-close_credit_card_account_7834.md) — closure after the decision.

## Evidence
- [D456 §Step 3](../sources/D456.html#s3)
