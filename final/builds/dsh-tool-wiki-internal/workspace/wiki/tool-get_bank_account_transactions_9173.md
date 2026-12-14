# tool: get_bank_account_transactions_9173

**Category:** [Bank accounts](tool-category-bank-accounts.md) · **Type:** read-only lookup · **Exact interface:** `get_bank_account_transactions_9173(account_id)`

## Use
Retrieve transaction history for a checking or savings account. Useful for reviewing activity, verifying fees, checking applied rebates, and investigating inquiries ([D018 §Overview](../sources/D018.html#s1)).

## Input and ordering
`account_id` — the bank account ID. Returns all transactions in reverse chronological order, most recent first ([D018 §Agent Tool Usage](../sources/D018.html#s2)).

## Fields
| Field | Meaning |
|---|---|
| `transaction_id` | Unique identifier |
| `account_id` | Account the transaction belongs to |
| `date` | MM/DD/YYYY |
| `description` | Transaction description |
| `amount` | USD; positive = credit, negative = debit |
| `type` | One of the enumerated types below |
| `status` | `'posted'` or `'pending'` |

Transaction types: `direct_deposit`, `debit_card_purchase`, `atm_withdrawal`, `atm_balance_inquiry`, `atm_fee`, `ach_transfer_in`, `ach_transfer_out`, `wire_transfer_in`, `wire_transfer_out`, `check_deposit`, `mobile_deposit`, `bill_pay`, `everyonepay`, `monthly_fee`, `overdraft_fee`, `fee_rebate`, `interest_credit`, `rebate_credit`, `fee_refund`.

Source: [D018 §Transaction Fields](../sources/D018.html#s3).

## Role in other workflows
- Debit dispute: find the transaction ID to dispute ([D031 §Tool Arguments](../sources/D031.html#s1)).
- Checking credit: confirm rebate/fee facts and prior credits ([D017 §Missing Rebates](../sources/D017.html#s3)).
- Savings interest correction/report: confirm the interest credit and amount ([D042](../sources/D042.html#s1); [D043](../sources/D043.html#s1)).

## Authorization
Read-only. Do not infer a write capability from this interface.

## Evidence
- [D018 §Overview](../sources/D018.html#s1)
- [D018 §Transaction Fields](../sources/D018.html#s3)
