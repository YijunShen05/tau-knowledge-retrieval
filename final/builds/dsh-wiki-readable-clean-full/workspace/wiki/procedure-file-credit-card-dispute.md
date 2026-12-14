---
{"id": "procedure-file-credit-card-dispute", "title": "File a credit card dispute and decide provisional credit", "type": "procedure", "aliases": ["Credit card transactions"]}
---

# File a credit card dispute and decide provisional credit

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Credit card transactions

**Question this procedure answers:** Is this credit card dispute eligible, and does it qualify for provisional credit?

Credit card disputes use a different reason list and a discretionary, tier-capped provisional-credit test. Do not apply the Regulation E debit rules.

## Steps

1. Gather the transaction, card last 4, customer identity and contact details, purchase date, issue-noticed date and desired resolution.
2. Select a valid dispute reason: unauthorized/fraudulent, duplicate, incorrect amount, goods/services not received, not as described, canceled subscription still charging, or refund never processed.
3. Confirm merchant contact for non-fraud disputes; it is required for provisional credit.
4. Test provisional credit: account at least 60 days old, eligible reason (goods/services not received only if purchased more than 30 days ago), amount at least $25 and within the tier cap, no more than 2 disputes in 12 months.
5. Apply the tier cap: Entry $2,500, Mid $5,000, Premium $10,000, Elite $15,000, Invitation $25,000.
6. File with file_credit_card_transaction_dispute_4829; if the card is being replaced, use cancel_and_reissue, otherwise keep_active.

## Conditions

- Valid reason; card last 4 and customer details; merchant contact for non-fraud; provisional-credit tests if requested.

## Exceptions and limits

- Provisional credit is not available for incorrect amount, not as described, canceled subscription still charging, refund never processed, amounts under $25, accounts under 60 days, or more than 2 prior disputes in 12 months.

## Rules used

| Rule | Detail | Applicability | Source | Ref |
|---|---|---|---|---|
| Credit card dispute reasons | Valid credit card dispute reasons are unauthorized/fraudulent charge, duplicate charge, incorrect amount, goods/services not received, goods/services not as described, canceled subscription still charging, and refund never processed. A partial refund requires a partial-refund amount. | Credit card disputes | [D481 §2](../sources/D481.html#s2) | `KU-POL-050` |
| Credit card provisional credit eligibility | Provisional credit requires an account open at least 60 days, an eligible reason (unauthorized/fraudulent, duplicate, or goods/services not received only if purchased more than 30 days ago), a disputed amount of at least $25 and within the tier cap, no more than 2 disputes in the past 12 months, and merchant contact for non-fraud disputes. | Credit card disputes | [D482 §2](../sources/D482.html#s2) | `KU-POL-051` |
| Credit card provisional credit caps | Maximum provisional credit by tier: Entry $2,500; Mid $5,000; Premium $10,000; Elite $15,000; Invitation $25,000. | Credit card disputes | [D482 §3](../sources/D482.html#s3) | `KU-POL-052` |

## Source articles

- [Filing a Credit Card Transaction Dispute (Internal)](../sources/D481.html#s1) — D481
- [Provisional Credit Eligibility Guidelines (Internal)](../sources/D482.html#s1) — D482
- [Checking User Dispute History (Internal)](../sources/D483.html#s1) — D483
- [How to Dispute a Credit Card Transaction](../sources/D485.html#s1) — D485
- [What is Provisional Credit?](../sources/D489.html#s1) — D489

## Notes

- The customer-facing article describes provisional credit as a possibility, not a guarantee; the internal article supplies the actual tests.

## Audit

- Source review: `audit/summary.md`.
