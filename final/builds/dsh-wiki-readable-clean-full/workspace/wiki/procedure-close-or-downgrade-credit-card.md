---
{"id": "procedure-close-or-downgrade-credit-card", "title": "Close or downgrade a credit card", "type": "procedure", "aliases": ["Credit card accounts"]}
---

# Close or downgrade a credit card

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Credit card accounts

**Question this procedure answers:** Can the card be closed, and should retention or a downgrade be offered first?

Credit-card closure has a zero-balance rule, a 60-day minimum age, a pending-replacement check, a 45-day rewards window and a 37-day annual-fee refund window. Retention comes before closure when the customer is eligible.

## Steps

1. Confirm the balance is $0.00 after pending transactions post, the account is at least 60 days old, and there is no pending replacement order.
2. Check closure-reason history; if there is a prior closure reason within the past year, skip retention and process the closure.
3. Log the reason and offer the applicable retention path: annual-fee waiver for 2+ year customers, downgrade for shorter tenure, rewards review, or a goodwill credit.
4. If the customer declines, process close_credit_card_account_7834 without pressure.
5. Tell the customer they have 45 days to redeem remaining rewards; an annual fee is fully refunded if closure occurs within 37 days of the fee posting.
6. For a downgrade, use downgrade_credit_card_3847 to Bronze (personal) or Business Bronze (business); the limit, account number and history are preserved.

## Conditions

- $0.00 balance; at least 60 days old; no pending replacement; customer request recorded.

## Exceptions and limits

- A card with a pending replacement order cannot be closed until the replacement is delivered or the order is cancelled.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Credit card closure eligibility | A credit card can be closed only with a $0.00 balance after pending transactions post, at least 60 days of account age, no pending replacement order, and no other blocker. Unredeemed rewards remain redeemable for 45 days; an annual fee is fully refunded if closure occurs within 37 days of the fee posting. | Credit card accounts | [D454 §1](../sources/D454.html#s1) | `KU-POL-043` |
| Credit card retention sequence | If an eligible customer asks to close, the retention flow checks closure-reason history, logs the reason, then offers: annual-fee waiver for 2+ year customers, downgrade to a no-annual-fee card for shorter tenure, rewards review, or a goodwill credit. If the customer declines, process the closure without pressure. | Credit card retention | [D456 §4](../sources/D456.html#s4) | `KU-POL-044` |
| Credit card downgrade | A customer can downgrade a personal card to the Bronze Rewards Card or a business card to the Business Bronze Rewards Card when they want to avoid an annual fee. Credit limit, account number and account history are preserved, and unredeemed rewards transfer at the same value. | Credit card product changes | [D461 §4](../sources/D461.html#s4) | `KU-POL-045` |

## Source articles

- [How can I close a credit card account?](../sources/D454.html#s1) — D454
- [Internal: Processing Credit Card Account Closures](../sources/D455.html#s1) — D455
- [Internal: Credit Card Retention Protocol](../sources/D456.html#s1) — D456
- [Internal: Downgrading a Credit Card to a No-Annual-Fee Card](../sources/D461.html#s1) — D461
- [Checking Pending Replacement Card Orders (Internal)](../sources/D467.html#s1) — D467

## Notes

- The retention article distinguishes 2+ year customers (annual-fee waiver) from shorter-tenure customers (downgrade).

## Audit

- Source review: `audit/summary.md`.
