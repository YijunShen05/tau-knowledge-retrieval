# tool: update_transaction_rewards_3847

**Category:** [Credit card disputes](tool-category-credit-disputes.md) · **Type:** discoverable write (corrects rewards on a transaction) · **Exact interface:** `update_transaction_rewards_3847(transaction_id, new_rewards_earned)`

## Workflow
1. Identify transactions from resolved disputes in `cash_back_disputes`.
2. Unlock this tool with [unlock_discoverable_agent_tool](tool-unlock_discoverable_agent_tool.md).
3. Recalculate rewards independently from card type, category and promotions; do **not** rely on `expected_rewards`.
4. Invoke through [call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md) with:
   - `transaction_id` — exact identifier.
   - `new_rewards_earned` — string `'X points'`, X a whole number.
5. Confirm in `credit_card_transaction_history`.
6. Retain calculation notes in the case record.

Source: [D471 §Required steps](../sources/D471.html#s2); [D471 §Compliance and accuracy](../sources/D471.html#s3).

## Value interpretation
All card rewards are stored as points after a legacy migration. For cash-back cards, 1 point = $0.01 when redeemed as a statement credit or checking-account credit; the EcoCard's sustainability points also redeem at $0.01/point ([D473 §Rewards representation](../sources/D473.html#s1)).

## Authorization
Only for resolved/approved cash-back disputes. The source does not authorize proactive reward changes outside that scenario.

## Evidence
- [D471 §Required steps](../sources/D471.html#s2)
- [D473 §Rewards representation](../sources/D473.html#s1)
