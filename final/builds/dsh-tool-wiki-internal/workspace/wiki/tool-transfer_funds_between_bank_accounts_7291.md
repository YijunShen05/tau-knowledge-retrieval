# tool: transfer_funds_between_bank_accounts_7291

**Category:** [Bank accounts](tool-category-bank-accounts.md) · **Type:** write (moves money) · **Exact interface:** `transfer_funds_between_bank_accounts_7291(source_account_id, destination_account_id, amount)`

## When to use
- Fund a new savings account's opening deposit from an existing checking account ([D010 §When the Agent Should Call This Tool](../sources/D010.html#s3)).
- Move funds between the customer's checking/savings accounts at their request.
- Consolidate balances before closing one of the customer's accounts.

Opening-deposit applicability: personal savings may transfer from the customer's checking to the newly opened savings if the customer authorizes immediate funding ([D002 §Agent Tool Usage](../sources/D002.html#s4)); business savings must use the qualifying OPEN business checking account that meets the 30-day tenure and $2,500 balance rules ([D004 §Tool: transfer_funds_between_bank_accounts_7291](../sources/D004.html#s6)).

## Preconditions — all apply
- Both source and destination are in `ACTIVE` or `OPEN` status.
- Source has sufficient available funds.
- Both accounts belong to the same customer and the customer authorized the transfer.
- `amount` is a positive USD value.
- Source and destination IDs are distinct and valid.

Source: [D010 §Preconditions and Validation](../sources/D010.html#s4).

## Procedure
1. Gather `source_account_id`, `destination_account_id` and `amount` in USD.
2. Validate statuses and available funds.
3. Call `transfer_funds_between_bank_accounts_7291(source_account_id, destination_account_id, amount)`.
4. On success, confirm completion and, if requested, share updated balances.
5. Document the action per internal procedures.

Source: [D010 §How to Execute (Agent Only)](../sources/D010.html#s5).

## Result checks
- Verify the transfer posted between the specified accounts.
- Confirm no duplicate transfer was initiated.
- If funding a new savings account, confirm the required opening deposit is reflected.

Source: [D010 §Post-Call Checks](../sources/D010.html#s6).

## Errors
| Condition | Handling |
|---|---|
| Insufficient funds | Offer to adjust the amount or choose another source after re-validating funds. |
| Invalid account status | Do not proceed; resolve status first. |
| Invalid or identical account IDs | Correct inputs before retrying. |
| Amount validation failure | Ensure amount is present, positive and in USD. |

Source: [D010 §Error Handling](../sources/D010.html#s7).

## 30-day fallback
For an opening deposit, if the customer declines or the transfer fails (e.g., insufficient funds), inform them they have 30 days to fund by internal transfer or external deposit, otherwise the account is closed ([D004 §Tool: transfer_funds_between_bank_accounts_7291](../sources/D004.html#s6); [D002 §Step-by-Step Procedure](../sources/D002.html#s3)).

## Authorization and sensitivity
This is a money-movement write. The customer must authorize the transfer and the accounts must be theirs. Do not use this tool as a substitute for the credit-card payoff tool; that separate interface is [pay_credit_card_from_checking_9182](tool-pay_credit_card_from_checking_9182.md).

## Evidence
- [D002 §Scope and Focus](../sources/D002.html#s1)
- [D004 §Description](../sources/D004.html#s1)
- [D010 §Description](../sources/D010.html#s1)
- [D010 §Agent Discoverable Tool](../sources/D010.html#s2)
- [D002 §Agent Tool Usage](../sources/D002.html#s4)
- [D004 §Tool: transfer_funds_between_bank_accounts_7291](../sources/D004.html#s6)
- [D010 §Preconditions and Validation](../sources/D010.html#s4)
- [D010 §Error Handling](../sources/D010.html#s7)
