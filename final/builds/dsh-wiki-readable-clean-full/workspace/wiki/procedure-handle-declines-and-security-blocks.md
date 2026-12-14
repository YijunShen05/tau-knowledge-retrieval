---
{"id": "procedure-handle-declines-and-security-blocks", "title": "Handle a declined card or security block", "type": "procedure", "aliases": ["Debit and credit cards"]}
---

# Handle a declined card or security block

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Debit and credit cards

**Question this procedure answers:** Why was the card declined, and can the block be cleared?

Declines split into card-status, account-status, fraud-alert, velocity-block, limit and balance causes. Clear only what the agent is authorized to clear; escalate bank-initiated security flags.

## Steps

1. Check card status: FROZEN → offer unfreeze; CLOSED → explain and offer a replacement; PENDING → activate; ACTIVE → continue.
2. Check the linked account status. If it is not OPEN, do not disclose SUSPENDED or RESTRICTED details; refer to a branch or the account-services line.
3. Check fraud_alert_active and alert_source. Clear a customer-initiated alert after verification; do not clear a bank-initiated alert — transfer to security.
4. Check velocity_blocked. A velocity block lifts after 30 minutes or can be cleared after identity verification.
5. For a PIN lock, score the fraud risk; 0–4 unlock, 5–7 ask whether the attempts were the customer’s, 8–10 ask location/time questions, 11–14 require callback/enhanced verification, 15+ cannot unlock. Any single 3-point flag escalates to a supervisor.
6. For a balance or limit decline, check authorization holds, pending transactions, overdraft settings and the card’s daily limits before quoting a cause.

## Conditions

- Verified customer for any clearance action.

## Exceptions and limits

- Bank-initiated fraud alerts and security holds cannot be cleared by customer service. Never disclose fraud decline codes (04, 07, 34, 59) to the customer.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Velocity block | A velocity block is an automatic temporary hold triggered by rapid or geographically distant transactions; it lifts after 30 minutes or can be cleared sooner after identity verification. | Debit card security | [D038 §4](../sources/D038.html#s4) | `KU-POL-027` |
| Bank-initiated fraud alerts | Customer-initiated fraud alerts can be cleared after identity verification and confirmation that transactions are legitimate. Bank-initiated alerts cannot be cleared by customer service and must go to the security team. | Debit card security | [D038 §6](../sources/D038.html#s6) | `KU-POL-028` |
| PIN-lock risk thresholds | PIN-lock unlocks use a fraud risk score: 0–4 low (standard verification), 5–7 medium (ask whether the attempts were the customer’s), 8–10 high (specific location/time questions), 11–14 very high (callback or enhanced verification), 15+ critical (cannot unlock; recommend closure/replacement). Any single flag at 3 points escalates to a supervisor. | Debit card PIN locks | [D040 §9](../sources/D040.html#s9) | `KU-POL-029` |

## Source articles

- [FAQ: Common Error Codes](../sources/D360.html#s1) — D360
- [Why does my account have a lower balance than I expected or have a negative balance?](../sources/D363.html#s1) — D363
- [Understanding Regulation E: Your Debit Card Consumer Protections](../sources/D037.html#s1) — D037
- [Internal: Managing Debit Card Security Alerts and Blocks](../sources/D038.html#s1) — D038
- [Internal: PIN Lock Investigation Protocol - Fraud Risk Scoring](../sources/D040.html#s1) — D040

## Notes

- The decline-code reference contains several code-specific scripts; use the source when a code is known rather than paraphrasing a security response.

## Audit

- Source review: `audit/summary.md`.
