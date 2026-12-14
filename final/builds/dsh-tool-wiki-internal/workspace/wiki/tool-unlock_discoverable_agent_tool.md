# tool: unlock_discoverable_agent_tool

**Category:** [Service protocols](tool-category-service-protocols.md) · **Type:** control/wrapper (unlocks a discoverable tool for the session) · **Observed call shape:** `unlock_discoverable_agent_tool(tool_name)` — the source shows a tool-name argument but does not give a formal signature.

## Use
Unlock a discoverable agent tool before calling it. The exact argument name is not formally specified; the examples below show a single tool-name string. The source uses it with a tool-name argument, e.g.:
- `unlock_discoverable_agent_tool("initial_transfer_to_human_agent_1822")` ([D478 §Protocol: Transfer Order](../sources/D478.html#s4))
- tool name `order_replacement_credit_card_7291` ([D463 §Tool workflow](../sources/D463.html#s3))
- tool name `apply_statement_credit_8472` ([D484 §Steps](../sources/D484.html#s2))
- `update_transaction_rewards_3847` ([D471 §Required steps](../sources/D471.html#s2))
- `pay_credit_card_from_checking_9182` ([D462 §Process](../sources/D462.html#s3))
- `file_credit_card_transaction_dispute_4829` ([D481 §Process Summary](../sources/D481.html#s1))

## Rule
Each discoverable tool must be unlocked before it can be called; do not skip the unlock step ([D478 §Protocol: Transfer Order](../sources/D478.html#s4)).

## Authorization
This unlocks an internal agent capability. It is not a customer-facing action and does not itself move money. Use only the tool intended for the current operation.

## Related
- [call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md)
- [tool-category-service-protocols](tool-category-service-protocols.md)

## Evidence
- [D478 §Required Agent Discoverable Tools](../sources/D478.html#s3)
- [D463 §Tool workflow](../sources/D463.html#s3)
- [D484 §Steps to Apply a Statement Credit](../sources/D484.html#s2)
- [D462 §Instructions for Passing the Tool](../sources/D462.html#s5)
- [D484 §Purpose](../sources/D484.html#s1)
