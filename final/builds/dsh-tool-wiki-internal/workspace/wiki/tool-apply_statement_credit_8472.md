# tool: apply_statement_credit_8472

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** discoverable write (statement credit) · **Exact interface:** `apply_statement_credit_8472(user_id, credit_card_account_id, amount, reason)`, called through the discoverable wrappers.

## Steps
1. Unlock with [unlock_discoverable_agent_tool](tool-unlock_discoverable_agent_tool.md), tool name `apply_statement_credit_8472`.
2. Prepare the arguments JSON with all required fields.
3. Call with [call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md), tool name and JSON string.
4. Confirm the credit appears as a **negative transaction** in the card's transaction history and reduces the statement balance.

Source: [D484 §Steps to Apply a Statement Credit](../sources/D484.html#s2).

## Arguments
| Argument | Required | Value |
|---|---|---|
| `user_id` | Yes | Customer's unique identifier. |
| `credit_card_account_id` | Yes | Card account to credit; find it with [get_credit_card_accounts_by_user](tool-get_credit_card_accounts_by_user.md). |
| `amount` | Yes (number) | Positive dollar amount, e.g., 25.00. |
| `reason` | Yes | Exact enum — see below. |

Source: [D484 §Tool Arguments](../sources/D484.html#s3).

## `reason` values
| Reason | Use |
|---|---|
| `goodwill_adjustment` | One-time courtesy credit for customer satisfaction. |
| `promotional_credit` | Credit from a promotional offer or campaign. |
| `annual_fee_reversal` | Reversal of an annual-fee charge. |
| `late_fee_reversal` | Reversal of a late-payment fee. |
| `interest_charge_reversal` | Reversal of interest charges. |
| `dispute_resolution` | Credit issued as part of dispute resolution. |
| `price_match` | Credit for a price-match guarantee. |
| `retention_offer` | Credit offered to retain a customer. |
| `error_correction` | Credit to correct a billing error. |
| `other` | Other reasons not covered above. |

Source: [D484 §Tool Arguments](../sources/D484.html#s3).

## Use contexts named by the source
Goodwill adjustments, promotional credits, fee reversals or other account credits ([D484 §Purpose](../sources/D484.html#s1)). `retention_offer` matches the retention workflow, but D456 says retention offers are **points or statement credit by tier**; confirm the amount before applying.

## Evidence
- [D484 §Purpose](../sources/D484.html#s1)
- [D484 §Steps to Apply a Statement Credit](../sources/D484.html#s2)
- [D484 §Tool Arguments](../sources/D484.html#s3)
