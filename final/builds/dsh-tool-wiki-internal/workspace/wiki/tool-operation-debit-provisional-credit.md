# Operation: debit card provisional-credit determination

**Operation type:** Regulation E eligibility decision. **Exact tool name:** unknown — the source names no provisional-credit issuance tool. Filing occurs through [file_debit_card_transaction_dispute_6281](tool-file_debit_card_transaction_dispute_6281.md).

## Timelines
- Standard accounts: issue within **10 business days** of dispute filing.
- New accounts (open less than 30 days): issue within **20 business days**.

Source: [D032](../sources/D032.html#s1).

## Required — all four conditions
1. Customer reported the unauthorized transaction within 60 days of the statement date showing it.
2. Dispute category is one of `unauthorized_transaction`, `card_present_fraud`, `card_not_present_fraud`, `atm_cash_discrepancy` or `duplicate_charge`.
3. Customer provided a written statement describing the unauthorized transaction.
4. Checking account is OPEN with no holds or restrictions.

Source: [D032](../sources/D032.html#s1).

## Not required, but discretionary
- Category is `goods_services_not_received`, `recurring_charge_after_cancellation`, `atm_deposit_not_credited` or `incorrect_amount`.
- Customer did not contact the merchant first for a non-fraud dispute.
- Customer shared their PIN voluntarily (`pin_compromised = 'yes_shared'`).
- Account is under 30 days old **and** the dispute is card-not-present.

Source: [D032](../sources/D032.html#s1).

## Amount
Full disputed amount, capped at the full transaction amount, reduced by the customer's liability offset if reporting was late ($50 or $500). Source: [D032](../sources/D032.html#s1).

## Investigation and reversal
- With provisional credit, investigation is 45 business days; international, non-US POS, or new-account cases extend to 90 days.
- If the investigation finds against the customer: reverse the credit, notify in writing at least 3 business days before reversal, and honor the customer's right to request supporting documentation.

Source: [D032](../sources/D032.html#s1).

## Use with the dispute tool
Set `provisional_credit_eligible` on [file_debit_card_transaction_dispute_6281](tool-file_debit_card_transaction_dispute_6281.md) from this determination; set `written_statement_provided` only when the customer agrees to use the conversation as the written statement ([D031](../sources/D031.html#s1)).

## Evidence
- [D032](../sources/D032.html#s1)
- [D031](../sources/D031.html#s1)
