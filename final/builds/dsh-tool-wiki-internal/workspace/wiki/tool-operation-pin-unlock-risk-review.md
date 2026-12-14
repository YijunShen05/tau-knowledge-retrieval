# Operation: PIN-lock fraud risk review

**Operation type:** risk assessment before unlocking a PIN-locked debit card. **Exact unlock tool name:** unknown — D040 never names the unlock interface. Do not invent a tool name. Card-closure and replacement tools are known and listed at the end.

**Sensitivity:** do **not** reveal the specific calculations to users ([D040 §Overview](../sources/D040.html#s1)).

## Step 1 — automatic escalation triggers
1. `pin_lock_reason = 'security_hold'`: chat agents cannot unlock; offer transfer to the security team.
2. Another card on the same account also has `pin_locked = TRUE`: investigate and score every card individually before any unlock.
3. Any card on the account was replaced in the last 90 days with `issue_reason = 'stolen'`: enhanced verification is required.

If any trigger is present, follow that path; otherwise continue. Source: [D040 §STEP 1](../sources/D040.html#s2).

## Step 2 — score the flags
Review declined transactions (`atm_withdrawal_declined` or `pos_declined`) and card data. Point rules:

| Category | Flag | Points |
|---|---|---|
| Location | A1 city mismatch | same city 0; same state 1; different state 2; different country 3 (critical) |
| Location | A2 location scatter | same location 0; 2 locations 1; 3+ locations 2 |
| Location | A3 travel conflict | all successful recent transactions home city while declines elsewhere +1; recent multi-city travel 0 |
| Time | B1 time of day | 6 AM–10 PM 0; 10 PM–12 AM 1; 12 AM–2 AM 2; 2 AM–6 AM 3 |
| Time | B2 since last legitimate PIN use | <24h 0; 1–7d 0; 7–30d 1; >30d 2 |
| Time | B3 attempt velocity | >5 min 0; 2–5 min 1; 1–2 min 2; <1 min 3 |
| Amount | C1 amount pattern | consistent 0; increasing 0; decreasing 2 |
| Amount | C2 round-number testing | mixed 0; all round hundreds 1 |
| Amount | C3 vs historical average | within 2x 0; 2–5x 1; >5x 2 |
| Amount | C4 vs daily limit | <50% 0; 50–80% 0; 80–100% 1; multiple attempts over limit 2 |
| Card history | D1 lock frequency (90 days) | 0 locks 0; 1 lock 1; 2 locks 2; 3+ locks 3 — 3+ requires PIN reset and cannot unlock |
| Card history | D2 card age | >1y 0; 6–12m 0; 3–6m 0; 1–3m 1; <1m 2 |
| Card history | D3 other card issues | none 0; another card velocity block +1; another card fraud alert +2 |
| Account | E1 account age | >2y 0; 1–2y 0; 6–12m 0; 3–6m 1; <3m 2 |
| Account | E2 overdraft history | none 0; 1 overdraft 1; 2+ 2 |
| Account | E3 low balance | >$500 0; $100–500 0; $50–100 1; <$50 2 |

Sources: [D040 §STEP 2](../sources/D040.html#s3), [Category A](../sources/D040.html#s4), [Category B](../sources/D040.html#s5), [Category C](../sources/D040.html#s6), [Category D](../sources/D040.html#s7), [Category E](../sources/D040.html#s8).

## Step 3 — apply thresholds
| Score | Risk | Required protocol |
|---|---|---|
| 0–4 | LOW | Unlock after standard identity verification. |
| 5–7 | MEDIUM | Unlock only after asking: "I see failed PIN attempts on your card. Were those attempts yours?" |
| 8–10 | HIGH | Ask specific location and time questions; unlock only if the customer confirms and gives a satisfactory explanation. |
| 11–14 | VERY HIGH | Cannot unlock on this call; require callback verification or enhanced verification (last 4 SSN + security question). |
| 15+ | CRITICAL | Cannot unlock; check for successful unauthorized transactions; recommend closure and replacement. |

If **any single flag equals 3 points**, escalate to supervisor review regardless of total score. Source: [D040 §STEP 3](../sources/D040.html#s9), [Single Flag Escalation](../sources/D040.html#s10).

## Step 4 — verification questions
For scores of 5 or higher, ask based on flags present:
- Location: "I see your card was locked after failed PIN attempts at [location]. Were you at that location?" Yes → remove location flags and recalculate; no → keep score and proceed cautiously.
- Amount pattern: read the attempted amounts back and ask whether the customer remembers trying them. Confirm → remove the amount-pattern flag; deny/confusion → keep it.
- Time of day (2+ points): ask whether the customer was using the card at that time. Confirmation → remove the time flag; "I was asleep" or similar → treat as critical/likely fraud.

Source: [D040 §STEP 4](../sources/D040.html#s11).

## Step 5 — post-unlock requirements
- 0 prior locks: standard unlock, no extra step.
- 1 prior lock: offer PIN-lock notifications.
- 2 prior locks: ask whether to reset the PIN, explaining this is the third lock in 90 days.
- 3+ prior locks: cannot unlock; reset the PIN.

Source: [D040 §STEP 5](../sources/D040.html#s12). Use [reset_debit_card_pin_6284](tool-reset_debit_card_pin_6284.md) when a reset is required.

## Step 6 — cannot unlock
1. Check transaction history for successful unauthorized transactions.
2. If found: file a dispute, close the card, order a replacement.
3. If none: explain the security concern and offer card closure/replacement, transfer to security, or PIN reset.

Source: [D040 §STEP 6](../sources/D040.html#s13). Related: [file_debit_card_transaction_dispute_6281](tool-file_debit_card_transaction_dispute_6281.md), [close_debit_card_4721](tool-close_debit_card_4721.md), [order_debit_card_5739](tool-order_debit_card_5739.md), [transfer_to_human_agents](tool-transfer_to_human_agents.md).

## Evidence
- [D040 §Overview](../sources/D040.html#s1)
- [D040 §STEP 1](../sources/D040.html#s2)
