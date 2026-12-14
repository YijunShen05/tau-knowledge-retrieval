---
{"id": "procedure-request-credit-limit-increase", "title": "Request a credit limit increase", "type": "procedure", "aliases": ["Credit card accounts"]}
---

# Request a credit limit increase

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Credit card accounts

**Question this procedure answers:** Does this account qualify for a credit limit increase, and how much can be requested?

A CLI request must pass three eligibility tests and stay within the maximum increase for the card tier. The request is submitted before the internal checks, but the agent must know the tier limits first.

## Steps

1. Confirm the requested increase does not exceed 25% of the current limit for Entry or 50% for Mid/Premium.
2. Submit submit_credit_limit_increase_request_7392 with the credit-card account ID, user ID and requested increase amount.
3. Check account age: 120 days Entry, 90 Mid, 60 Premium.
4. Check the cooldown since the last approved request: 120/90/60 days. Denied requests do not start a cooldown.
5. Check utilization is below 70%/80%/90% and the required on-time payment history (6 months Entry, 3 months Mid/Premium).
6. Approve with approve_credit_limit_increase_5847 or deny with deny_credit_limit_increase_5848 and a valid denial reason.

## Conditions

- Requested increase within the tier maximum; account age, cooldown, utilization and payment history all pass.

## Exceptions and limits

- A prior denied request does not block a new request on cooldown grounds; other denial reasons (past due, pending dispute, pending replacement) still apply.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| CLI eligibility by tier | All three tests must be met: minimum account age 120/90/60 days (Entry/Mid/Premium), cooldown 120/90/60 days after an approved request, and utilization below 70%/80%/90%. Denied requests do not start a cooldown. | Credit limit increase requests | [D458 §2](../sources/D458.html#s2) | `KU-POL-046` |
| CLI payment history and maximum increase | Consecutive on-time payment months required: Entry 6, Mid 3, Premium 3. Maximum increase per request: 25% of the current limit for Entry, 50% for Mid and Premium. | Credit limit increase requests | [D459 §2](../sources/D459.html#s2) | `KU-POL-047` |

## Source articles

- [How can I request a CLI?](../sources/D457.html#s1) — D457
- [CLI Eligibility Requirements by Card Tier](../sources/D458.html#s1) — D458
- [Internal: CLI Payment History and Approval Criteria](../sources/D459.html#s1) — D459
- [Internal: Processing CLI Approvals and Denials](../sources/D460.html#s1) — D460

## Notes

- The Entry-tier age/cooldown table renders “$120”; the surrounding prose and examples establish 120 days.

## Audit

- Source review: `audit/summary.md`.
