# Service protocols, escalations and referrals

**Scope:** human-agent transfer protocols, transfer reason codes, direct-deposit inquiries, checking referral terms and link generation, incident-specific escalation, and account-recovery bypass verification.

## Transfer and escalation
- [transfer_to_human_agents](tool-transfer_to_human_agents.md) — reason-code selection plus the standard transfer endpoint.
- [initial_transfer_to_human_agent_0218](tool-initial_transfer_to_human_agent_0218.md) — preliminary transfer for purchase-decline and incident sequences.
- [initial_transfer_to_human_agent_1822](tool-initial_transfer_to_human_agent_1822.md) — first preliminary transfer for the 11/13 incident.
- [tool-operation-direct-deposit-inquiry](tool-operation-direct-deposit-inquiry.md) — timing guidance and the exactly-eight-request rule.
- [tool-operation-incident-1113-transfer](tool-operation-incident-1113-transfer.md) — payment-not-reflected incident transfer order.
- [tool-operation-incident-1114-credit-bureau](tool-operation-incident-1114-credit-bureau.md) — erroneous credit-bureau reporting incident.

## Referrals
- [tool-operation-checking-referral-program](tool-operation-checking-referral-program.md) — eligibility, rolling-window limits, bonus conditions and statuses.
- [get_referral_link](tool-get_referral_link.md) — user-run link generation; agents must not generate links.

## Recovery and verification
- [tool-operation-account-recovery-bypass](tool-operation-account-recovery-bypass.md) — exact bypass-code checks and field mapping.
- [log_verification](tool-log_verification.md) — verification log with bypass-code field entries.

## Discoverable-tool plumbing
- [unlock_discoverable_agent_tool](tool-unlock_discoverable_agent_tool.md)
- [call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md)

## Evidence
- [D041 §Overview](../sources/D041.html#s1)
- [D366 §Protocol](../sources/D366.html#s1)
- [D476 §Pre-check before providing the referral tool](../sources/D476.html#s1)
- [D556 §Purpose and scope](../sources/D556.html#s1)
