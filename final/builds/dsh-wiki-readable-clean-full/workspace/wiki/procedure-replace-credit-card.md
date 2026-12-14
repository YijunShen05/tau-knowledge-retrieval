---
{"id": "procedure-replace-credit-card", "title": "Order a credit card replacement", "type": "procedure", "aliases": ["Credit card accounts"]}
---

# Order a credit card replacement

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Credit card accounts

**Question this procedure answers:** How fast can a replacement card arrive, and what does it cost?

Credit-card replacement has a standard free shipping option and a tier-priced expedited option, plus a 60-day replacement-count limit.

## Steps

1. Look up the credit-card account and confirm the customer is eligible for a replacement.
2. Ask whether the customer wants standard (7–10 business days, free) or expedited (2–3 business days).
3. Quote the expedited fee by tier: $15 Entry, $10 Mid, $0 Premium and above.
4. Check the 60-day replacement count: 2 Entry, 3 Mid, 4 Premium and above. A request beyond the cap needs manual review.
5. Unlock and call order_replacement_credit_card_7291, capturing the customer’s fee acknowledgment when a fee applies.

## Conditions

- Eligible credit-card account; replacement count within the 60-day tier cap.

## Exceptions and limits

- Premium and above receive complimentary expedited shipping; the 60-day cap still applies.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Credit card replacement shipping | Standard shipping is 7–10 business days and free. Expedited is 2–3 business days and costs $15 for Entry, $10 for Mid, and $0 for Premium and above. | Credit card replacements | [D463 §2](../sources/D463.html#s2) | `KU-POL-048` |
| Credit card replacement limits | Replacement requests are limited in a 60-day period: Entry 2, Mid 3, Premium and above 4. A request beyond the limit needs manual review. | Credit card replacements | [D466 §2](../sources/D466.html#s2) | `KU-POL-049` |

## Source articles

- [How to Order a Replacement Credit Card (Internal)](../sources/D463.html#s1) — D463
- [Credit Card Replacement Shipping Options and Fees](../sources/D464.html#s1) — D464
- [What Happens When You Order a Replacement Card](../sources/D465.html#s1) — D465
- [Why was your credit card replacement request rejected](../sources/D466.html#s1) — D466
- [Checking Pending Replacement Card Orders (Internal)](../sources/D467.html#s1) — D467

## Notes

- The debit-card replacement table is a different program with a rolling 12-month window; do not use it for credit cards.

## Audit

- Source review: `audit/summary.md`.
