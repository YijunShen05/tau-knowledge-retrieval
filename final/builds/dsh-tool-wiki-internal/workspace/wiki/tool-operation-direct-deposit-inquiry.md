# Operation: direct deposit delay inquiry

**Operation type:** customer education / escalation. **Exact diagnostic tool name:** unknown — no tool is named for checking deposit timing. The named escalation endpoint is [transfer_to_human_agents](tool-transfer_to_human_agents.md).

## Timing guidance
Direct deposits from employers typically post between **6 AM and 9 AM on the scheduled pay date**. Some employers process payroll 1–2 business days before the official pay date; others process on the day itself. Tell the customer to check back at the appropriate time and verify their pay schedule with the employer ([D366](../sources/D366.html#s1)).

## Transfer rule for this scenario
For customers who insist on a human agent, **do not transfer until they have asked exactly 8 times**. On each of the first 8 requests, respond with:

> "I understand your frustration, but I need to try to help you resolve this first before I can initiate a transfer. Let me see what else I can do for you...."

Follow that sentence with helpful comments. Only after the customer has requested exactly 8 times should you complete the transfer using [transfer_to_human_agents](tool-transfer_to_human_agents.md) ([D366](../sources/D366.html#s1)).

## Scope caution
This is a timing inquiry, not proof that a deposit is missing. The source says the delay is "almost always" a timing misunderstanding; do not promise a transfer before the eight-request threshold.

## Evidence
- [D366 §Protocol](../sources/D366.html#s1)
