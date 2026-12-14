# tool: apply_credit_card_account_flag_6147

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** write (applies an annual-fee waiver flag) · **Exact interface:** `apply_credit_card_account_flag_6147(credit_card_account_id, user_id, flag_type, expiration_date, reason)`

## Use
Apply a one-year annual-fee waiver for a customer with **2+ years** of tenure during retention ([D456 §Step 4](../sources/D456.html#s4)). For customers under 2 years, offer a downgrade instead via [downgrade_credit_card_3847](tool-downgrade_credit_card_3847.md).

## Arguments
| Argument | Required | Value |
|---|---|---|
| `credit_card_account_id` | Yes | Account to apply the waiver to. |
| `user_id` | Yes | Customer's unique identifier. |
| `flag_type` | Yes | `'annual_fee_waived'`. |
| `expiration_date` | Yes | One year from today, MM/DD/YYYY. |
| `reason` | Yes | `'loyalty_benefit'` for long-tenured customers. |

Source: [D456 §Step 4](../sources/D456.html#s4).

## Evidence
- [D456 §Step 4](../sources/D456.html#s4)
