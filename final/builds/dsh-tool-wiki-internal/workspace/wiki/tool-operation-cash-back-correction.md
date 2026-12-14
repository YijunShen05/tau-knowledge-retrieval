# Operation: apply corrections after a resolved cash-back dispute

**Operation type:** post-resolution correction. **Tool:** [update_transaction_rewards_3847](tool-update_transaction_rewards_3847.md), a discoverable agent tool. Submission of the original cash-back dispute is user-run via [submit_cash_back_dispute_0589](tool-submit_cash_back_dispute_0589.md).

## Steps
1. Look up the user's resolved disputes in the `cash_back_disputes` database to identify the `transaction_id` values needing adjustment.
2. Unlock the internal tool with [unlock_discoverable_agent_tool](tool-unlock_discoverable_agent_tool.md) and tool name `update_transaction_rewards_3847`.
3. Recalculate the correct rewards from the card type, transaction category and any applicable promotions. **Do not rely on any `expected_rewards` field** in the dispute record; independently verify rates and eligibility.
4. Call [call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md) to invoke [update_transaction_rewards_3847](tool-update_transaction_rewards_3847.md) with:
   - `transaction_id` — exact transaction identifier
   - `new_rewards_earned` — string formatted `'X points'` with a whole-number value
5. Confirm the update in `credit_card_transaction_history` after the call.
6. Retain the calculation notes in the internal case record.

Source: [D471 §Required steps](../sources/D471.html#s2); [D471 §Compliance and accuracy](../sources/D471.html#s3).

## Points-to-cash conversion
D473 explains that all credit card rewards are stored as "points" after a legacy migration. For cash-back cards, 1 point = $0.01 when redeemed as a statement credit or checking-account credit. The cash-back cards named by the source are Bronze Rewards, Silver Rewards, Gold Rewards, Platinum Rewards, Diamond Elite, Crypto-Cash Back, Business Bronze Rewards, Business Silver Rewards, Green Rewards, Silver Zoom, Business Gold Rewards and Business Platinum Rewards. The only true points card is the EcoCard, whose sustainability points also redeem at $0.01/point. Apply this when verifying the `'X points'` value ([D473 §Rewards representation](../sources/D473.html#s1)).

## Authorization and scope
This is a write to transaction rewards. It applies only to **resolved and approved** cash-back disputes; the source does not authorize proactive reward changes outside that workflow.

## Evidence
- [D471 §Overview](../sources/D471.html#s1)
- [D471 §Required steps](../sources/D471.html#s2)
- [D473 §Rewards representation](../sources/D473.html#s1)
