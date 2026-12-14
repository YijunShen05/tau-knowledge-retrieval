# tool: submit_cash_back_dispute_0589

**Category:** [Credit card disputes](tool-category-credit-disputes.md) · **Type:** user-run tool (submits a cash-back dispute) · **Exact interface:** `submit_cash_back_dispute_0589(user_id, transaction_id)`

## When
Use when a customer believes the cash back received for a particular credit card transaction differs from what they should have received. Applies to all credit card transactions ([D470 §When to use this](../sources/D470.html#s1)).

## How
This is a **customer-run** tool. Tell the customer to run it with their own `user_id` and the specific `transaction_id` for the purchase ([D470 §How to submit the dispute](../sources/D470.html#s2)).

## Agent notes
- Confirm the customer has the correct `transaction_id` before they submit.
- Do not collect sensitive card details; the tool uses the identifiers provided by the user.
- Supporting context (category or promotion expectations) may be requested later during review, but submission starts with this tool.

Source: [D470 §Agent notes](../sources/D470.html#s3).

## Follow-up
After resolution/approval, use [update_transaction_rewards_3847](tool-update_transaction_rewards_3847.md) under [tool-operation-cash-back-correction](tool-operation-cash-back-correction.md).

## Evidence
- [D470 §When to use this](../sources/D470.html#s1)
- [D470 §How to submit the dispute](../sources/D470.html#s2)
