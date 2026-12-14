# Bank account operations

**Scope:** personal and business checking/savings account opening, closure, lookup, transfers, credits, and account-product recommendations.

## Read in this order
1. Identify the customer and the account type.
2. Check eligibility with [get_all_user_accounts_by_user_id_3847](tool-get_all_user_accounts_by_user_id_3847.md) where the source requires an account lookup.
3. Open with [open_bank_account_4821](tool-open_bank_account_4821.md), or close with [close_bank_account_7392](tool-close_bank_account_7392.md).
4. Fund or move money with [transfer_funds_between_bank_accounts_7291](tool-transfer_funds_between_bank_accounts_7291.md).
5. Confirm the result using the post-call checks on the relevant tool page.

## Opening
- [open_bank_account_4821](tool-open_bank_account_4821.md) covers personal checking, personal savings, business checking and business savings. Eligibility, `account_class` rules and funding deadlines differ by product and are kept in the product sections of that page.
- The optional opening-deposit transfer is documented on [transfer_funds_between_bank_accounts_7291](tool-transfer_funds_between_bank_accounts_7291.md). Personal and business savings both have a 30-day funding window if the customer declines an immediate transfer ([D002 §Step-by-Step Procedure](../sources/D002.html#s3); [D004 §Step-by-Step Procedure](../sources/D004.html#s3)).
- Product recommendation priorities are in [tool-operation-account-recommendation](tool-operation-account-recommendation.md). They apply only after the customer's stated requirements are met.

## Closing
- [close_bank_account_7392](tool-close_bank_account_7392.md) carries the four product-specific closure rule sets, early-closure fees, notice periods and approval requirements. Read the section for the actual account type; do not apply one product's fee table to another.
- Use [get_all_user_accounts_by_user_id_3847](tool-get_all_user_accounts_by_user_id_3847.md) to verify status, balances and linked accounts before closing ([D009 §When to Use](../sources/D009.html#s2)).

## Servicing
- [get_bank_account_transactions_9173](tool-get_bank_account_transactions_9173.md) — read-only transaction history; used to verify missing rebates, fee errors, interest credits and disputed transactions.
- [apply_checking_account_credit_5829](tool-apply_checking_account_credit_5829.md) — write credit to a checking account only, with a one-call and 14-day cooldown rule.
- [apply_savings_account_credit_6831](tool-apply_savings_account_credit_6831.md) — write credit to a savings account for interest correction, fee refund or approved goodwill.
- [submit_interest_discrepancy_report_7294](tool-submit_interest_discrepancy_report_7294.md) — backend report that follows the customer credit.

## Evidence
- [D001 §Opening Procedure](../sources/D001.html#s2)
- [D005 §Closure Procedure](../sources/D005.html#s3)
- [D009 §Overview](../sources/D009.html#s1)
- [D010 §How to Execute (Agent Only)](../sources/D010.html#s5)
