# tool: open_bank_account_4821

**Category:** [Bank accounts](tool-category-bank-accounts.md) · **Type:** write (creates a bank account) · **Exact interface:** `open_bank_account_4821(user_id, account_type, account_class)`

## When to use
Call after identity verification, eligibility checks and confirmation of the customer's desired `account_class`. The agent calls this tool directly on the customer's behalf; do not ask the customer to call it or provide tool parameters ([D002 §Agent Tool Usage](../sources/D002.html#s4); [D004 §Agent Tool Instructions](../sources/D004.html#s4)).

## Arguments
| Argument | Required value / source |
|---|---|
| `user_id` | The authenticated customer's user identifier ([D002 §Agent Tool Usage](../sources/D002.html#s4)). |
| `account_type` | For savings, set to `'savings'` ([D002 §Step-by-Step Procedure](../sources/D002.html#s3); [D004 §Tool: open_bank_account_4821](../sources/D004.html#s5)). The exact literal for checking is **not stated** in the checking-account articles. |
| `account_class` | The exact official account name confirmed with the customer. For personal checking, personal savings and business savings, sources require a full official name ending in `Account` ([D001 §Opening Procedure](../sources/D001.html#s2); [D002 §Step-by-Step Procedure](../sources/D002.html#s3); [D004 §Step-by-Step Procedure](../sources/D004.html#s3)). |

`account_class` examples: personal checking `'Blue Account'`, `'Green Account (checking)'`; personal savings `'Silver Plus Account'`, `'Gold Account'`; business savings `'Bronze Saver Account'`, `'Silver Saver Account'`. Business checking lists `Navy Blue`, `Cobalt Blue`, `True Blue`, etc.; D003 does not state an `Account`-suffix requirement ([D003 §Opening Procedure](../sources/D003.html#s2)).

## Eligibility by product
### Personal checking
All must be true: customer verified; at least 18; does not exceed 4 personal checking accounts; no checking account closed for cause in the past 6 months ([D001 §Eligibility Requirements](../sources/D001.html#s1)).

### Personal savings
All must be true: customer verified; at least one active Rho-Bank checking account; fewer than 5 personal savings accounts; no accounts in collections and no negative balances; checking account tenure at least 14 days. Do not proceed if any item is unmet ([D002 §Eligibility Requirements](../sources/D002.html#s2)).

Handling: at 5 savings accounts, do not open; explain the maximum. Under 14 days, advise when eligible. Collections/negative balances must be resolved first ([D002 §Decision Points and Handling](../sources/D002.html#s5)).

### Business checking
All must be true: customer verified; at least one existing personal checking account with status OPEN; no more than 6 business checking accounts; no accounts with status CLOSED; the existing checking account has a balance of at least $500 ([D003 §Eligibility Requirements](../sources/D003.html#s1)).

### Business savings
All must be true: customer verified; at least one business checking account with status OPEN; fewer than 4 business savings accounts; no accounts with negative balances; at least one existing business checking account open at least 30 days; that account has a current balance of at least $2,500. Use the account meeting both tenure and balance as the source for any opening-deposit transfer ([D004 §Eligibility Requirements](../sources/D004.html#s2)).

## Procedure
1. Verify customer identity.
2. Check the product eligibility list above.
3. Confirm the exact `account_class` and capture it.
4. Call `open_bank_account_4821`.
5. For savings, decide the opening deposit with the customer:
   - Immediate transfer authorized → [transfer_funds_between_bank_accounts_7291](tool-transfer_funds_between_bank_accounts_7291.md).
   - Customer declines → 30 days to fund by internal transfer or external deposit, otherwise the account is closed ([D002 §Step-by-Step Procedure](../sources/D002.html#s3); [D004 §Step-by-Step Procedure](../sources/D004.html#s3)).

## Result and follow-up
- Personal savings: creates the new account; arrange and confirm the opening deposit or the 30-day deadline ([D002 §Agent Tool Usage](../sources/D002.html#s4)).
- Business savings: returns a new savings account record; capture `account_id` for the subsequent transfer ([D004 §Tool: open_bank_account_4821](../sources/D004.html#s5)).
- Post-opening: if funded, complete the transfer and confirm success; if deferred, communicate the 30-day deadline and closure consequence ([D004 §Post-Opening Actions](../sources/D004.html#s8)).
- The checking-account articles do not state the return fields; treat them as unstated.

## Authorization and sensitivity
This is an account-opening write. Identity verification and eligibility are prerequisites; the source does not authorize bypassing them. Do not expose tool details to the customer ([D004 §Agent Tool Instructions](../sources/D004.html#s4)).

## Cross-links
- [tool-operation-account-recommendation](tool-operation-account-recommendation.md) — promotional selection before opening a business account.
- [transfer_funds_between_bank_accounts_7291](tool-transfer_funds_between_bank_accounts_7291.md) — optional opening deposit.
- [get_all_user_accounts_by_user_id_3847](tool-get_all_user_accounts_by_user_id_3847.md) — account/eligibility lookup.

## Evidence
- [D002 §Scope and Focus](../sources/D002.html#s1)
- [D004 §Description](../sources/D004.html#s1)
- [D001 §Opening Procedure](../sources/D001.html#s2)
- [D002 §Agent Tool Usage](../sources/D002.html#s4)
- [D003 §Opening Procedure](../sources/D003.html#s2)
- [D004 §Checklist Before Opening](../sources/D004.html#s7)
- [D004 §Tool: open_bank_account_4821](../sources/D004.html#s5)
