---
{"id": "procedure-open-personal-savings", "title": "Open a personal savings account", "type": "procedure", "aliases": ["Personal savings applicants"]}
---

# Open a personal savings account

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Personal savings applicants

**Question this procedure answers:** Can this customer open a personal savings account, and what happens if it is not funded?

Personal savings has five preconditions and a 30-day funding rule. The opening deposit can be transferred immediately from checking or deferred.

## Steps

1. Verify identity and confirm at least one active Rho-Bank checking account held for at least 14 days.
2. Confirm fewer than 5 personal savings accounts and no accounts in collections or with negative balances.
3. Confirm the exact account_class (for example “Silver Plus Account” or “Gold Account”).
4. Call open_bank_account_4821 with account_type “savings” and the confirmed account_class.
5. Offer to transfer the opening deposit now with transfer_funds_between_bank_accounts_7291; if the customer declines, state the 30-day funding deadline and that the account will be closed if unfunded.

## Conditions

- Verified customer; at least 14 days of checking tenure; fewer than 5 personal savings accounts; no collections or negative balances.

## Exceptions and limits

- If the checking account is younger than 14 days, tell the customer when it becomes eligible. If the customer defers funding, document the 30-day acknowledgment.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Personal savings accounts | A personal savings account requires verification, at least one active Rho-Bank checking account held 14 days, fewer than 5 personal savings accounts, and no accounts in collections or with negative balances. If the opening deposit is not transferred immediately, the account must be funded within 30 days or it is closed. | Personal savings applicants | [D002 §1](../sources/D002.html#s1) | `KU-POL-002` |

## Source articles

- [Internal: Opening Personal Savings Accounts](../sources/D002.html#s1) — D002

## Notes

- The source does not state a minimum opening deposit for the generic personal savings procedure; product pages carry product-specific opening minimums.

## Audit

- Source review: `audit/summary.md`.
