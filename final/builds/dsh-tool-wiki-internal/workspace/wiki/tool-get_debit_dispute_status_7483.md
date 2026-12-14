# tool: get_debit_dispute_status_7483

**Category:** [Debit card disputes](tool-category-debit-disputes.md) · **Type:** read-only lookup · **Exact interface:** `get_debit_dispute_status_7483(user_id)`

## Use
Retrieve all debit card disputes filed by the customer and check status ([D035](../sources/D035.html#s1)).

## Returned fields
`dispute_id`, `transaction_id`, `account_id`, `dispute_category`, `disputed_amount`, `filing_date`, `status`, `provisional_credit_issued`, `provisional_credit_amount`, `provisional_credit_date`, `expected_resolution_date`, `resolution`, `resolution_date`.

Source: [D035](../sources/D035.html#s1).

## Status values
`OPEN`, `PENDING_DOCUMENTATION`, `UNDER_REVIEW`, `PROVISIONAL_CREDIT_ISSUED`, `RESOLVED_CUSTOMER_FAVOR`, `RESOLVED_BANK_FAVOR`, `RESOLVED_PARTIAL`, `PROVISIONAL_REVERSED`, `CLOSED_NO_RESPONSE`.

Source: [D035](../sources/D035.html#s1).

## Timeline monitoring
- Provisional credit within **10 days** (**20** for new accounts).
- Investigation within **45 days** (**90** for international/POS).
- If a dispute appears to exceed timelines, escalate to a supervisor.

Source: [D035](../sources/D035.html#s1).

## Cross-links
- [file_debit_card_transaction_dispute_6281](tool-file_debit_card_transaction_dispute_6281.md)
- [tool-operation-debit-provisional-credit](tool-operation-debit-provisional-credit.md)

## Evidence
- [D035](../sources/D035.html#s1)
