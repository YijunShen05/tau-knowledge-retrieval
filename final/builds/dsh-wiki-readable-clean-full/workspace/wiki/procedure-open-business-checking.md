---
{"id": "procedure-open-business-checking", "title": "Open a business checking account", "type": "procedure", "aliases": ["Business checking applicants"]}
---

# Open a business checking account

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Business checking applicants

**Question this procedure answers:** Can this business open a checking account, and which product fits?

Business checking opening requires an existing personal checking relationship and a $500 balance on that relationship, in addition to the account-count and status tests.

## Steps

1. Verify identity and confirm the customer’s personal checking account is OPEN with at least $500.
2. Confirm no more than 6 business checking accounts and no accounts with CLOSED status.
3. Confirm the exact account_class from the business checking options (for example Navy Blue, Cobalt Blue or True Blue).
4. Call open_bank_account_4821 with the business customer’s user_id and the confirmed account_class.
5. If multiple products meet the customer’s requirements, apply any active recommendation priority (see the time-bound recommendation procedure) without overriding the customer’s needs.

## Conditions

- Verified customer; at least one OPEN personal checking account with a $500 balance; at most 6 business checking accounts; no CLOSED accounts.

## Exceptions and limits

- If the personal checking balance is below $500, the application cannot proceed until it is funded.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Business checking accounts | A business checking account requires verification, at least one OPEN personal checking account, no more than 6 business checking accounts, no CLOSED accounts, and an existing checking balance of at least $500. | Business checking applicants | [D003 §1](../sources/D003.html#s1) | `KU-POL-003` |
| Business checking recommendation priority (Nov 2025) | From 2025-11-01 to 2025-11-30, when several business checking accounts meet all stated requirements, recommend Sky Blue first and Lime Green second; only recommend another account if neither fits. | Agent recommendations, November 2025 | [D013 §1](../sources/D013.html#s1) | `KU-POL-067` |
| Business checking recommendation priority (Oct–Nov 2025) | From 2025-10-12 to 2025-11-12, when several business checking accounts meet all stated requirements, recommend Lime Green first and Hunter Green second. | Agent recommendations, October–November 2025 | [D014 §1](../sources/D014.html#s1) | `KU-POL-068` |

## Source articles

- [Internal: Opening Business Checking Accounts](../sources/D003.html#s1) — D003
- [Internal: Business Checking Account Promotion - November 2025](../sources/D013.html#s1) — D013
- [Internal: Business Checking Account Promotion - October 2025](../sources/D014.html#s1) — D014

## Notes

- The two promotion notices have different active windows and different priority orders; check the date before applying either.

## Audit

- Source review: `audit/summary.md`.
