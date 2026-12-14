# tool: pay_credit_card_from_checking_9182

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** write (moves money from checking to a credit card) · **Exact interface:** `pay_credit_card_from_checking_9182(user_id, checking_account_id, credit_card_account_id, amount)`

## Discoverable-tool handling
This tool is discoverable. The source requires:
1. `unlock_discoverable_agent_tool` to unlock `pay_credit_card_from_checking_9182` for the session.
2. `call_discoverable_agent_tool` to pass the arguments.

Source: [D462 §Instructions for Passing the Tool](../sources/D462.html#s5); [D462 §Process](../sources/D462.html#s3).

## Prerequisites
1. Verify identity.
2. Confirm the customer has a Rho-Bank checking account with sufficient funds.
3. Look up the checking account and credit card account to obtain IDs and verify balances.
4. Confirm the payment amount and obtain authorization to transfer.

Source: [D462 §Prerequisites](../sources/D462.html#s4).

## Arguments
| Argument | Required | Value |
|---|---|---|
| `user_id` | Yes | Customer's unique identifier. |
| `checking_account_id` | Yes | Checking account to debit. |
| `credit_card_account_id` | Yes | Credit card account to credit. |
| `amount` | Yes (float) | Payment in dollars; positive and **cannot exceed** the checking balance or the credit card outstanding balance. |

Source: [D462 §Tool Arguments](../sources/D462.html#s4).

## Procedure
1. Verify identity.
2. Confirm sufficient checking funds.
3. Confirm the card's outstanding balance.
4. Confirm the amount and authorization.
5. Unlock the tool with [unlock_discoverable_agent_tool](tool-unlock_discoverable_agent_tool.md).
6. Call it via [call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md).

Source: [D462 §Process](../sources/D462.html#s3).

## Result
The checking account is debited and the credit card balance reduced by the same amount. Confirmation includes the new balances for both accounts ([D462 §Tool Arguments](../sources/D462.html#s4)).

## Evidence
- [D462 §Purpose](../sources/D462.html#s1)
- [D462 §Prerequisites](../sources/D462.html#s2)
- [D462 §Instructions for Passing the Tool](../sources/D462.html#s5)
