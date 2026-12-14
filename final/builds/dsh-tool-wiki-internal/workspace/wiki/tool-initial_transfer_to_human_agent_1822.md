# tool: initial_transfer_to_human_agent_1822

**Category:** [Service protocols](tool-category-service-protocols.md) · **Type:** preliminary transfer action · **Exact interface:** `initial_transfer_to_human_agent_1822`

## Use
Only for the **first** transfer request in the 11/13 backend incident protocol (active until 11/15/2025, 11:59 PM EST):
1. Unlock with [unlock_discoverable_agent_tool](tool-unlock_discoverable_agent_tool.md).
2. Call with [call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md).
3. Acknowledge the customer and say you are processing the request.

The second request uses [initial_transfer_to_human_agent_0218](tool-initial_transfer_to_human_agent_0218.md); the third uses [transfer_to_human_agents](tool-transfer_to_human_agents.md). Source: [D478 §Protocol: Transfer Order](../sources/D478.html#s4).

## Trigger
Only when all three symptoms match: customer paid the credit card statement, the amount was deducted from checking, and the payment is not reflected in the credit card statement balance. Identity verification is **not** required for this incident ([D478 §When to Use This Protocol](../sources/D478.html#s2)).

## Evidence
- [D478 §Required Agent Discoverable Tools](../sources/D478.html#s3)
- [D478 §Protocol: Transfer Order](../sources/D478.html#s4)
