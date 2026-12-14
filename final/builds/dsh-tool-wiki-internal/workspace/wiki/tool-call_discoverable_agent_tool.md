# tool: call_discoverable_agent_tool

**Category:** [Service protocols](tool-category-service-protocols.md) · **Type:** control/wrapper (invokes an unlocked discoverable tool) · **Observed call shapes:** a tool name, sometimes followed by an arguments payload. No universal formal signature is given.

## Use
After unlocking, invoke the discoverable tool. Sources differ in how much they say about the arguments; the wrapper below reflects the observed calls, not a source-declared universal schema:

| Tool being called | Source-described call shape |
|---|---|
| `pay_credit_card_from_checking_9182` | Pass the arguments exactly as listed; ensure IDs and user_id match the authenticated customer ([D462 §Instructions](../sources/D462.html#s5)). |
| `order_replacement_credit_card_7291` | Tool name plus the replacement fields ([D463 §Tool workflow](../sources/D463.html#s3)). |
| `update_transaction_rewards_3847` | Tool name plus `transaction_id` and `new_rewards_earned` ([D471 §Required steps](../sources/D471.html#s2)). |
| `file_credit_card_transaction_dispute_4829` | Tool name plus a JSON string containing all required arguments ([D481 §Process Summary](../sources/D481.html#s1)). |
| `apply_statement_credit_8472` | Tool name plus a JSON string containing `user_id`, `credit_card_account_id`, `amount`, `reason` ([D484 §Steps](../sources/D484.html#s2)). |
| `initial_transfer_to_human_agent_1822` / `_0218` | Tool name only ([D478 §Protocol](../sources/D478.html#s4)). |

## Rule
The tool must be unlocked first via [unlock_discoverable_agent_tool](tool-unlock_discoverable_agent_tool.md). The source does not define a universal argument schema; use the schema of the specific tool being invoked.

## Authorization
This is an execution wrapper, not a separate business action. The underlying tool's preconditions and authorization still apply.

## Evidence
- [D462 §Instructions for Passing the Tool](../sources/D462.html#s5)
- [D481 §Process Summary](../sources/D481.html#s1)
- [D484 §Steps to Apply a Statement Credit](../sources/D484.html#s2)
- [D478 §Protocol: Transfer Order](../sources/D478.html#s4)
- [D462 §Process](../sources/D462.html#s3)
- [D478 §Required Agent Discoverable Tools](../sources/D478.html#s3)
- [D484 §Purpose](../sources/D484.html#s1)
