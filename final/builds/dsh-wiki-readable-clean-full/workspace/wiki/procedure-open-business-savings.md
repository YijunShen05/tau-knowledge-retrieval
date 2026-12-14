---
{"id": "procedure-open-business-savings", "title": "Open a business savings account", "type": "procedure", "aliases": ["Business savings applicants"]}
---

# Open a business savings account

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Business savings applicants

**Question this procedure answers:** Can this business open a savings account, and what funding relationship is required?

Business savings requires an OPEN business checking account at least 30 days old with at least $2,500, fewer than 4 business savings accounts, and no negative balances.

## Steps

1. Verify identity and identify the qualifying OPEN business checking account (30+ days, $2,500+).
2. Confirm fewer than 4 business savings accounts and no negative balances.
3. Confirm the exact account_class (for example “Bronze Saver Account” or “Silver Saver Account”).
4. Call open_bank_account_4821 with account_type “savings” and the confirmed account_class.
5. Offer to transfer the opening deposit from the qualifying checking account; if declined, state the 30-day funding deadline and closure consequence.

## Conditions

- Verified customer; qualifying business checking account (30 days, $2,500); fewer than 4 business savings accounts; no negative balances.

## Exceptions and limits

- If the transfer fails for insufficient funds, the customer still has 30 days to fund the account by internal transfer or external deposit.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Business savings accounts | A business savings account requires verification, an OPEN business checking account at least 30 days old with at least $2,500, fewer than 4 business savings accounts, and no negative balances. If the opening deposit is deferred, the account must be funded within 30 days or it is closed. | Business savings applicants | [D004 §1](../sources/D004.html#s1) | `KU-POL-004` |

## Source articles

- [Internal: Opening Business Savings Accounts](../sources/D004.html#s1) — D004

## Notes

- The account_class list is illustrative; use the full official name ending in “Account”.

## Audit

- Source review: `audit/summary.md`.
