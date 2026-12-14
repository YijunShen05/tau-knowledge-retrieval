# tool: submit_interest_discrepancy_report_7294

**Category:** [Bank accounts](tool-category-bank-accounts.md) · **Type:** write (creates a backend report) · **Exact interface:** `submit_interest_discrepancy_report_7294(account_id, user_id, expected_apy, actual_apy, amount_difference)`

## When to submit
1. Missing APY boost (qualifying checking-savings pairing not applied).
2. Incorrect tier rate (higher tier qualified but lower rate applied).
3. Missing relationship bonus.
4. Any other discrepancy between expected and actual interest credited.

Source: [D043](../sources/D043.html#s1).

## Arguments
| Argument | Value |
|---|---|
| `account_id` | Savings account ID with the discrepancy. |
| `user_id` | Customer's unique identifier. |
| `expected_apy` | Percentage, e.g., `2.775` for 2.775%. |
| `actual_apy` | Percentage actually applied, e.g., `2.5` for 2.5%. |
| `amount_difference` | Dollar difference between expected and actual interest. |

Source: [D043](../sources/D043.html#s1).

## Procedure
1. Verify identity and account ownership.
2. Look up accounts with [get_all_user_accounts_by_user_id_3847](tool-get_all_user_accounts_by_user_id_3847.md).
3. Check transaction history with [get_bank_account_transactions_9173](tool-get_bank_account_transactions_9173.md) to find the interest credit.
4. Review the savings product documentation for all APY components: base rate, tier rate, linked checking boost, credit card bonuses, relationship bonus.
5. Calculate the expected APY by adding applicable components.
6. Calculate the discrepancy.
7. If a discrepancy exists, first apply a credit with [apply_savings_account_credit_6831](tool-apply_savings_account_credit_6831.md).
8. Then submit this report.

Source: [D043](../sources/D043.html#s1).

## Ordering rule
Always apply the customer credit **before** submitting the report. The report is for backend investigation; the credit resolves the customer's immediate concern ([D043](../sources/D043.html#s1); [D042](../sources/D042.html#s1)).

## Evidence
- [D043](../sources/D043.html#s1)
