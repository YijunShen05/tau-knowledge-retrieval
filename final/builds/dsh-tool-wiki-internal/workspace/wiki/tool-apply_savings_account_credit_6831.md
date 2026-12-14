# tool: apply_savings_account_credit_6831

**Category:** [Bank accounts](tool-category-bank-accounts.md) · **Type:** write (credits a savings account) · **Exact interface:** `apply_savings_account_credit_6831(account_id, amount, credit_type)`

## Eligible circumstances — only these
1. **Interest correction:** interest was miscalculated due to a system error (missing APY boost, incorrect tier rate, missing relationship bonus). Verify account/APY components with [get_all_user_accounts_by_user_id_3847](tool-get_all_user_accounts_by_user_id_3847.md), review the interest credit with [get_bank_account_transactions_9173](tool-get_bank_account_transactions_9173.md), calculate the correct interest, and determine the difference.
2. **Fee refund:** a fee was incorrectly charged (e.g., excess withdrawal fee within limits, maintenance fee when the balance requirement was met).
3. **Goodwill credit:** exceptional inconvenience due to bank error. Rare; amounts over $25 typically require supervisor approval.

Source: [D042](../sources/D042.html#s1).

## Arguments
| Argument | Value |
|---|---|
| `account_id` | Savings account ID. |
| `amount` | Positive dollar amount greater than 0. |
| `credit_type` | `'interest_correction'`, `'fee_refund'` or `'goodwill_credit'`. |

Source: [D042](../sources/D042.html#s1).

## Procedure
1. Verify identity and account ownership.
2. Confirm the account is a savings account.
3. Verify one eligible circumstance.
4. Calculate the correct credit amount.
5. Call `apply_savings_account_credit_6831`.
6. Inform the customer of the credit and new balance.

Source: [D042](../sources/D042.html#s1).

## Interest correction follow-up
After applying the credit, submit an interest discrepancy report with [submit_interest_discrepancy_report_7294](tool-submit_interest_discrepancy_report_7294.md) so the backend can fix the underlying issue ([D042](../sources/D042.html#s1)). D043 states the credit must be applied **before** the report ([D043](../sources/D043.html#s1)).

## Scope and authorization
Do not use this tool on a checking account; use [apply_checking_account_credit_5829](tool-apply_checking_account_credit_5829.md). The three credit types are exhaustive for this source.

## Evidence
- [D042](../sources/D042.html#s1)
- [D043](../sources/D043.html#s1)
