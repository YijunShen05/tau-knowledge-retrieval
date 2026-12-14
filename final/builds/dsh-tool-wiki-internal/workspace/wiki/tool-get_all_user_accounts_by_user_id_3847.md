# tool: get_all_user_accounts_by_user_id_3847

**Category:** [Bank accounts](tool-category-bank-accounts.md) · **Type:** read-only lookup · **Exact interface:** `get_all_user_accounts_by_user_id_3847(user_id)`

## When to use
- Checking eligibility for new accounts: existing account status, balances, tenure, number of accounts.
- Verifying pre-closure requirements.
- Looking up account details for customer-service inquiries.

Source: [D009 §When to Use](../sources/D009.html#s2).

## Input and output
Input: the customer's `user_id`. Output: all account information, including `account_id`, `account_type`, `account_class`, `status`, `balance` and `date_opened` ([D009 §Parameters](../sources/D009.html#s3)).

## Role in other workflows
- Savings interest correction: verify account details and APY components ([D042](../sources/D042.html#s1)).
- Interest discrepancy report: look up the customer's accounts ([D043](../sources/D043.html#s1)).
- Account opening and closure: confirm status, balance and account counts before the write.

## Authorization and sensitivity
Read-only. The source does not authorize changes through this tool. Treat account data under internal privacy rules.

## Evidence
- [D009 §Overview](../sources/D009.html#s1)
- [D009 §Parameters](../sources/D009.html#s3)
