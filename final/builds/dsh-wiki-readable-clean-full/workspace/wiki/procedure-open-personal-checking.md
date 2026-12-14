---
{"id": "procedure-open-personal-checking", "title": "Open a personal checking account", "type": "procedure", "aliases": ["Personal checking applicants"]}
---

# Open a personal checking account

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Personal checking applicants

**Question this procedure answers:** Can this customer open a personal checking account, and how is it opened?

This procedure covers identity verification, the four eligibility tests, account-class selection and the opening tool. It applies only to personal checking; business and savings products use different tests.

## Steps

1. Verify the customer’s identity and confirm the verification status on file.
2. Check all four eligibility tests: at least 18; no more than 4 personal checking accounts; no checking account closed for cause in the past 6 months; identity verified.
3. Confirm the exact account_class using the full official name ending in “Account” (for example “Blue Account” or “Green Account (checking)”).
4. Call open_bank_account_4821 with the user_id, account_type “checking” and the confirmed account_class.
5. Confirm the new account details and any opening-deposit instruction.

## Conditions

- The customer must be verified and at least 18.
- The customer must not exceed 4 personal checking accounts.
- No checking account may have been closed for cause in the past 6 months.

## Exceptions and limits

- If the customer exceeds the account cap or has a recent closure for cause, do not open the account; explain the specific test that failed.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Personal checking accounts | To open a personal checking account the customer must be verified, at least 18, hold no more than 4 personal checking accounts, and have no checking account closed for cause in the past 6 months. | Personal checking applicants | [D001 §1](../sources/D001.html#s1) | `KU-POL-001` |

## Source articles

- [Internal: Opening Personal Checking Accounts](../sources/D001.html#s1) — D001
- [Internal: Opening Personal Savings Accounts](../sources/D002.html#s1) — D002

## Notes

- The source does not state a minimum opening deposit for personal checking; do not infer one.

## Audit

- Source review: `audit/summary.md`.
