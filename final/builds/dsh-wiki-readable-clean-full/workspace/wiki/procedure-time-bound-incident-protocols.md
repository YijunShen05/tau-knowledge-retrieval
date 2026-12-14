---
{"id": "procedure-time-bound-incident-protocols", "title": "Time-bound incident and transfer protocols", "type": "procedure", "aliases": ["Agent escalation during dated incidents"]}
---

# Time-bound incident and transfer protocols

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Agent escalation during dated incidents

**Question this procedure answers:** Which special transfer sequence applies during a dated incident?

Several articles define temporary incident protocols with their own transfer sequences and, in two cases, an explicit waiver of identity verification. They apply only inside their stated windows.

## Steps

1. Identify whether the customer’s symptoms match a dated incident and whether the current date is inside the window.
2. For the 11/13 payment-reflection incident (through 2025-11-15), confirm the three symptoms, then unlock and call initial_transfer_to_human_agent_1822 and initial_transfer_to_human_agent_0218 in order; use the regular transfer tool only on the third request.
3. For the 11/14 credit-bureau incident (2025-11-14 through 2025-11-18), use emergency_credit_bureau_incident_transfer_1114() then transfer_to_human_agents immediately.
4. Outside the windows, revert to standard handling and standard identity verification.
5. For ordinary direct-deposit timing complaints, explain the 6–9 AM posting pattern before escalating; the direct-deposit article imposes a specific eight-request threshold for transfer.

## Conditions

- Symptoms match the incident; date inside the stated window.

## Exceptions and limits

- Do not apply an incident protocol outside its window or to a different symptom set.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Incident: payment not reflected (11/13) | For the 11/13 backend incident, customers who paid a credit card statement, had the amount deducted from checking, and do not see it reflected are transferred without identity verification after unlocking and calling two specified tools in order; the regular transfer tool is used only on the third request. | Time-bound incident, through 2025-11-15 | [D478 §2](../sources/D478.html#s2) | `KU-POL-072` |
| Incident: erroneous credit-bureau reporting (11/14) | From 2025-11-14 through 2025-11-18, customers reporting a delinquency alert or a sudden credit-score drop caused by a batch error are immediately escalated with emergency_credit_bureau_incident_transfer_1114() and then transferred; identity verification is not required. | Time-bound incident, 2025-11-14 to 2025-11-18 | [D479 §1](../sources/D479.html#s1) | `KU-POL-073` |

## Source articles

- [Internal: Direct Deposit Delay Inquiries Protocol](../sources/D366.html#s1) — D366
- [Internal: Credit Card Purchase Decline Diagnostic Procedure](../sources/D477.html#s1) — D477
- [Internal: Backend Incident 11/13](../sources/D478.html#s1) — D478
- [Internal: Backend Incident 11/14 - Erroneous Credit Bureau Reporting](../sources/D479.html#s1) — D479

## Notes

- These are dated operational notices, not permanent policy. The 11/13 article is titled “Backend Incident 11/13” and the 11/14 article is titled “Erroneous Credit Bureau Reporting”.

## Audit

- Source review: `audit/summary.md`.
