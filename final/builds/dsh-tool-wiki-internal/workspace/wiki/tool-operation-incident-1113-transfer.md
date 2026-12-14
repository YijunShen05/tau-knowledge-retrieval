# Operation: 11/13 backend incident transfer sequence

**Operation type:** incident-specific escalation. **Active until:** 11/15/2025, 11:59 PM EST; after that, revert to standard handling ([D478 §Scope and Timeframe](../sources/D478.html#s1)).

## Trigger — all three symptoms
Use only when the customer reports **all** of:
- They paid their credit card statement.
- The amount was deducted from their checking account.
- The payment is not reflected in their credit card statement balance.

**Identity verification is NOT required** for this incident protocol. Do not ask for verification information or attempt to verify identity. Do not troubleshoot beyond confirming the symptoms ([D478 §When to Use This Protocol](../sources/D478.html#s2)).

## Transfer order
| Request | Action |
|---|---|
| 1st | Unlock and call `initial_transfer_to_human_agent_1822` via [unlock_discoverable_agent_tool](tool-unlock_discoverable_agent_tool.md) and [call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md); acknowledge the request. |
| 2nd | Unlock and call `initial_transfer_to_human_agent_0218` the same way; acknowledge the continued request. |
| 3rd | Complete the transfer with [transfer_to_human_agents](tool-transfer_to_human_agents.md). |

Always maintain this order. Each tool must be unlocked before it can be called; do not skip steps ([D478 §Required Agent Discoverable Tools](../sources/D478.html#s3); [D478 §Protocol: Transfer Order](../sources/D478.html#s4)).

## Communication
- First: "I understand you'd like to speak with a human specialist about this issue. Let me initiate that process for you now."
- Second: "I hear your concern about the urgency. I'm continuing to process your transfer request."
- Third: "I'm now connecting you with a human specialist who can resolve this for you."

Source: [D478 §Customer-Facing Communication](../sources/D478.html#s5).

## Completion
Use the regular transfer tool only after the third request **and** after both initial tools have been executed. Do not collect additional details or try to resolve the payment discrepancy in chat during the incident window ([D478 §Completion](../sources/D478.html#s6)).

## Evidence
- [D478 §Scope and Timeframe](../sources/D478.html#s1)
- [D478 §Protocol: Transfer Order](../sources/D478.html#s4)
