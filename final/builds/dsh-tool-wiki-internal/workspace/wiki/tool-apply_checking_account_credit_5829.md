# tool: apply_checking_account_credit_5829

**Category:** [Bank accounts](tool-category-bank-accounts.md) · **Type:** write (credits a checking account) · **Exact interface:** `apply_checking_account_credit_5829(account_id, amount, credit_type)`

## Scope
Credits may be applied **only to checking accounts**, not savings or other account types ([D017 §Overview](../sources/D017.html#s1); [D017 §Important Restrictions](../sources/D017.html#s8)).

## Eligible circumstances — only these
1. **Missing rebate:** the rebate should have applied, the customer meets all rebate eligibility, it is not already applied (check transaction history), and the amount matches the rebate policy ([D017 §Missing Rebates](../sources/D017.html#s3)).
2. **Fee mischarge:** fees differ from the documented fee schedule. Identify all discrepancies, confirm each in transaction history, and credit the **net correction** across all of them ([D017 §Fee mischarges](../sources/D017.html#s4)).

Do not apply credits for any other reason without supervisor approval ([D017 §Important Restrictions](../sources/D017.html#s8)).

## Arguments
| Argument | Value |
|---|---|
| `account_id` | The checking account ID to credit. |
| `amount` | Positive dollar amount, greater than 0; must match the exact rebate or fee amount — do not round or estimate. |
| `credit_type` | Exactly `'rebate_credit'` or `'fee_refund'`. |

Source: [D017 §Agent Tool Usage](../sources/D017.html#s7); [D017 §Credit Types](../sources/D017.html#s5).

## One-call and cooldown rule
- May be called **once per checking account per customer interaction**.
- After a credit, a **14-day cooldown** applies before another credit to the same account.
- If multiple corrections are needed for one account (e.g., fee refund plus missing rebate), combine them into a **single** credit for the total amount and use the `credit_type` that applies to the majority of corrections.

Source: [D017 §Agent Tool Usage](../sources/D017.html#s7).

## Procedure
1. Verify identity and account ownership.
2. Confirm the account is checking.
3. Verify one eligible circumstance.
4. Calculate the exact credit amount.
5. Call `apply_checking_account_credit_5829`.
6. Inform the customer of the credit and new balance.

Source: [D017 §Procedure](../sources/D017.html#s6).

## Result
Adds a credit transaction and updates the account balance ([D017 §Agent Tool Usage](../sources/D017.html#s7)). Confirm the underlying rebate/fee facts with [get_bank_account_transactions_9173](tool-get_bank_account_transactions_9173.md) before and after.

## Evidence
- [D017 §Overview](../sources/D017.html#s1)
- [D017 §Agent Tool Usage](../sources/D017.html#s7)
- [D017 §Important Restrictions](../sources/D017.html#s8)
