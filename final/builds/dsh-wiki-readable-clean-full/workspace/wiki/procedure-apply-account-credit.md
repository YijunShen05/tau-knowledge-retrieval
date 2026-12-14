---
{"id": "procedure-apply-account-credit", "title": "Apply a checking or savings account credit", "type": "procedure", "aliases": ["Account corrections"]}
---

# Apply a checking or savings account credit

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Account corrections

**Question this procedure answers:** When may an agent credit an account for a missing rebate, fee error or interest error?

Checking and savings credits have different authorized reasons and different sequencing. Checking credits are limited to missing rebates and fee mischarges; savings credits cover interest corrections, fee refunds and rare goodwill.

## Steps

1. Verify identity and account ownership, and confirm the account type is the one the credit tool supports.
2. For checking: confirm a missing rebate or a fee mischarge, calculate the exact amount, and combine multiple corrections into one credit. Use apply_checking_account_credit_5829 once per account per interaction; a 14-day cooldown follows.
3. For savings: confirm an interest correction, fee refund or goodwill circumstance. Apply the credit with apply_savings_account_credit_6831; goodwill over $25 typically needs supervisor approval.
4. For an interest correction, apply the credit first, then submit submit_interest_discrepancy_report_7294 with expected APY, actual APY and the dollar difference.
5. Tell the customer the credit and the new balance.

## Conditions

- Verified identity and ownership; documented eligible circumstance; exact amount.

## Exceptions and limits

- Checking credits cannot be applied to savings. Savings credits are not a general fee-refund tool. Do not round or estimate the credit.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Checking account credits | Agents may credit a checking account only for a missing rebate or a fee mischarge, with the exact amount, one credit call per account per interaction and a 14-day cooldown. Multiple corrections on one account must be combined into a single credit. | Checking account adjustments | [D017 §7](../sources/D017.html#s7) | `KU-POL-034` |
| Savings interest corrections | When savings interest is wrong, the agent first applies a credit for the discrepancy and then submits an interest discrepancy report for the backend fix. Correctable causes include a missing APY boost, wrong tier rate, missing relationship bonus or another system calculation error. | Savings account adjustments | [D043 §1](../sources/D043.html#s1) | `KU-POL-035` |

## Source articles

- [Internal: Applying Credits and Rebates to Checking Accounts](../sources/D017.html#s1) — D017
- [Notice Something Wrong on Your Statement? We Can Help](../sources/D019.html#s1) — D019
- [Internal: Applying Credits to Savings Accounts](../sources/D042.html#s1) — D042
- [Internal: Submitting Interest Discrepancy Reports](../sources/D043.html#s1) — D043

## Notes

- The checking tool may be called only once per account per interaction; multiple corrections must be combined.

## Audit

- Source review: `audit/summary.md`.
