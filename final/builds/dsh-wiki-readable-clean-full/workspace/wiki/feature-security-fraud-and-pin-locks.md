---
{"id": "feature-security-fraud-and-pin-locks", "title": "Security alerts, velocity blocks and PIN locks", "type": "feature", "aliases": []}
---

# Security alerts, velocity blocks and PIN locks

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** Why was the card blocked or PIN-locked, and can it be cleared?

Fraud alerts, temporary blocks, PIN-lock risk scoring and escalation.

**Ask first:** Is the card frozen, fraud-flagged, velocity-blocked or PIN-locked, and who initiated the flag?

## How to choose

- A velocity block is temporary (30 minutes) and can be cleared after verification. A customer-initiated fraud alert can be cleared after verification. A bank-initiated fraud alert cannot be cleared by customer service.
- A PIN lock uses a 0–15+ risk score; 15+ cannot be unlocked, and any single 3-point flag escalates to a supervisor.
- Lost/stolen card codes are security-sensitive: some decline codes must not be disclosed to the customer.

## Rules by product family

This is a cross-product procedure rather than a product-specific value. The registered rules are listed under Cross-product rules and exceptions below; the products this feature applies to are listed separately at the end.

## Cross-product rules and exceptions

- **Velocity block.** A velocity block is an automatic temporary hold triggered by rapid or geographically distant transactions; it lifts after 30 minutes or can be cleared sooner after identity verification. Applies to: Debit card security. ([D038 §4](../sources/D038.html#s4); `KU-POL-027`)
- **Bank-initiated fraud alerts.** Customer-initiated fraud alerts can be cleared after identity verification and confirmation that transactions are legitimate. Bank-initiated alerts cannot be cleared by customer service and must go to the security team. Applies to: Debit card security. ([D038 §6](../sources/D038.html#s6); `KU-POL-028`)
- **PIN-lock risk thresholds.** PIN-lock unlocks use a fraud risk score: 0–4 low (standard verification), 5–7 medium (ask whether the attempts were the customer’s), 8–10 high (specific location/time questions), 11–14 very high (callback or enhanced verification), 15+ critical (cannot unlock; recommend closure/replacement). Any single flag at 3 points escalates to a supervisor. Applies to: Debit card PIN locks. ([D040 §9](../sources/D040.html#s9); `KU-POL-029`)
- **Human-agent transfer reason codes.** Transfer reason codes are tiered: Tier 1 specific operational (fraud, closure, deceased, legal, ownership dispute, complex billing, abuse, third party, system error, unavailable-offer refusal), Tier 2 knowledge gap, Tier 3 customer disposition, and Tier 4 “other”. Always use the highest applicable tier. Applies to: Agent escalation. ([D041 §1](../sources/D041.html#s1); `KU-POL-071`)
- **Authorization holds.** An authorization hold is a temporary reduction of available funds that may not appear as a posted transaction; it is released when the merchant finalizes, reduces or drops the charge. Timing depends on the merchant. Applies to: Debit and credit card transactions. ([D361 §1](../sources/D361.html#s1); `KU-POL-074`)
- **Insufficient-funds decline diagnosis.** For a decline that appears to be insufficient funds, check authorization holds, pending transactions and overdraft settings before concluding the balance is short. Holds often release in 1–3 business days; POS/ATM overdraft coverage requires Regulation E opt-in. Applies to: Debit card declines. ([D363 §4](../sources/D363.html#s4); `KU-POL-075`)
- **Error and refresh-cache support.** For a website or app issue, the agent gives the user the refresh_cache() tool rather than walking through browser settings. If the issue persists across devices and networks, or involves a security concern, escalate. Applies to: Digital banking troubleshooting. ([D359 §2](../sources/D359.html#s2); `KU-POL-076`)

## Unresolved differences

- A velocity block, a customer-initiated fraud alert, a bank-initiated fraud alert and a PIN lock are four different states with different clearance paths.

## Where this feature applies

These links establish scope, not a product-specific rule. The operative rule is above or in the linked procedure.

- [Blue Account](product-chk-blue.md) — Mid
- [Bluest Account](product-chk-bluest.md) — Elite
- [Dark Green Account](product-chk-dark-green.md) — Student
- [Evergreen Account](product-chk-evergreen.md) — Premium
- [Gold Years Account](product-chk-gold-years.md) — Senior
- [Green Account (checking)](product-chk-green.md) — Mid
- [Green Fee-Free Account](product-chk-green-fee-free.md) — Entry
- [Light Blue Account](product-chk-light-blue.md) — Entry
- [Light Green Account](product-chk-light-green.md) — Teen
- [Purple Account](product-chk-purple.md) — Travel

## Procedures

- [Handle a declined card or security block](procedure-handle-declines-and-security-blocks.md)

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
