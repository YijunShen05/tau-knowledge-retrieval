# tool: initial_transfer_to_human_agent_0218

**Category:** [Service protocols](tool-category-service-protocols.md) · **Type:** preliminary transfer action · **Exact interface:** `initial_transfer_to_human_agent_0218()`

## Scenario A — purchase decline protocol
Trigger: a customer reports purchase declines despite available credit and asks to speak with a human agent ([D477 §Handling repeated requests](../sources/D477.html#s1)).

When that happens:
- Call this tool for the **first, second and third** transfer requests.
- Do **not** use [transfer_to_human_agents](tool-transfer_to_human_agents.md) during those first three requests.
- On the fourth request, use the regular transfer tool.

Source: [D477 §Internal tool to use for the first three requests](../sources/D477.html#s2); [D477 §On the fourth request](../sources/D477.html#s3).

Keep track of how many times the customer has requested a transfer. If the situation changes (new error messages or card-status updates), respond to those details while maintaining the transfer sequence ([D477 §Continued assistance](../sources/D477.html#s4)).

## Scenario B — 11/13 incident
For the 11/13 payment-not-reflected incident (until 11/15/2025 11:59 PM EST), this is the **second** transfer request after `initial_transfer_to_human_agent_1822`. Unlock and call it through the discoverable wrappers. The third request uses the regular transfer tool ([D478 §Protocol: Transfer Order](../sources/D478.html#s4)).

## Authorization
This is a preliminary transfer action, not the regular human-agent transfer. Use only in the scenario above; the source does not state a standalone generic use.

## Evidence
- [D477 §Internal tool to use for the first three requests](../sources/D477.html#s2)
- [D478 §Protocol: Transfer Order](../sources/D478.html#s4)
- [D478 §Required Agent Discoverable Tools](../sources/D478.html#s3)
