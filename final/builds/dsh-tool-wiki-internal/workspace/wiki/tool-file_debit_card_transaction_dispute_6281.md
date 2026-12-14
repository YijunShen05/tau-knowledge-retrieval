# tool: file_debit_card_transaction_dispute_6281

**Category:** [Debit card disputes](tool-category-debit-disputes.md) · **Type:** write (files a dispute; `card_action` is metadata only) · **Exact interface:** `file_debit_card_transaction_dispute_6281` with the 16 arguments below.

## Before filing — liability notice
Tell the customer their liability exposure based on when they noticed the unauthorized activity:
- Reported within **2 business days** of the statement: maximum **$50**.
- Reported within **60 days**: maximum **$500**.
- Reported **after 60 days**: unlimited liability; the customer may not recover funds.

If multiple duplicate transactions exist, dispute the **earliest (first)** one. Source: [D031](../sources/D031.html#s1).

## Pre-filing requirements
1. Customer verified.
2. Transaction at least **$1.00**.
3. Transaction within **60 days** old.
4. Open disputes do not exceed the checking-account tier maximum: Entry 2, Mid 3, Premium 4, Elite 5. Limits are per account, not per customer.
5. Debit card is linked to an **OPEN** checking account.
6. For ATM disputes, determine Rho-Bank vs third-party; different processes apply.

Source: [D031](../sources/D031.html#s1).

## Arguments
| # | Argument | Required value |
|---|---|---|
| 1 | `transaction_id` | ID from [get_bank_account_transactions_9173](tool-get_bank_account_transactions_9173.md). |
| 2 | `account_id` | Checking account linked to the card. |
| 3 | `card_id` | Debit card ID. |
| 4 | `user_id` | Customer's Rho-Bank user ID. |
| 5 | `dispute_category` | Exact enum — see below. |
| 6 | `transaction_date` | MM/DD/YYYY. |
| 7 | `discovery_date` | MM/DD/YYYY. |
| 8 | `disputed_amount` | Float, dollars. |
| 9 | `transaction_type` | Exact enum — see below. |
| 10 | `card_in_possession` | Boolean; ask whether the physical card is still in their possession. |
| 11 | `pin_compromised` | `'yes_shared'`, `'yes_observed'`, `'no'`, `'unknown'`. |
| 12 | `contacted_merchant` | Boolean; required for non-fraud disputes. |
| 13 | `police_report_filed` | Boolean; for fraud over $500, ask and recommend a report if none. |
| 14 | `written_statement_provided` | Boolean; required for Reg E provisional credit. The conversation can serve as the statement if the customer agrees. |
| 15 | `provisional_credit_eligible` | Boolean; determine from [tool-operation-debit-provisional-credit](tool-operation-debit-provisional-credit.md). |
| 16 | `card_action` | Exact enum; metadata only — perform the action separately. |

Source: [D031](../sources/D031.html#s1).

Exact customer questions named by the source:
- `card_in_possession`: "Do you still have your physical debit card in your possession?"
- `pin_compromised`: "Do you believe your PIN may have been compromised?"
- `contacted_merchant`: "Have you attempted to resolve this directly with the merchant?"
- `written_statement_provided`: "Are you willing to provide a written statement describing what happened? We can use this conversation as your written statement if you agree."

## `dispute_category` values
`unauthorized_transaction`, `atm_cash_discrepancy`, `atm_deposit_not_credited`, `duplicate_charge`, `incorrect_amount`, `goods_services_not_received`, `recurring_charge_after_cancellation`, `card_present_fraud`, `card_not_present_fraud`.

Fraud classification: if fraud is suspected, use `card_present_fraud` for in-store/physical transactions or `card_not_present_fraud` for online/phone. Use `unauthorized_transaction` only when fraud is **not** suspected.

## `transaction_type` values
`pin_purchase`, `signature_purchase`, `online_purchase`, `atm_withdrawal`, `atm_deposit`, `recurring_payment`, `person_to_person`.

## `card_action` mapping
| Dispute category | `card_action` |
|---|---|
| `card_present_fraud` | `close_and_reissue` |
| `card_not_present_fraud` | `close_and_reissue` |
| `unauthorized_transaction` | `freeze_pending_investigation` |
| `atm_cash_discrepancy` | `keep_active` |
| `atm_deposit_not_credited` | `keep_active` |
| `duplicate_charge` | `keep_active` |
| `incorrect_amount` | `keep_active` |
| `goods_services_not_received` | `keep_active` |
| `recurring_charge_after_cancellation` | `keep_active` |

Source: [D031](../sources/D031.html#s1).

## Multiple disputes on the same card
Record each dispute's own `card_action` from its category (do not change individual dispute parameters). After filing all, perform the **most severe** actual card action once: `close_and_reissue` > `freeze_pending_investigation` > `keep_active`. Example: one dispute maps to `keep_active`, another to `freeze_pending_investigation`; record those values respectively, then call [freeze_debit_card_3892](tool-freeze_debit_card_3892.md) once.

## Follow-up
`card_action` is metadata only. Separately:
- `close_and_reissue` → [close_debit_card_4721](tool-close_debit_card_4721.md) + [order_debit_card_5739](tool-order_debit_card_5739.md).
- `freeze_pending_investigation` → [freeze_debit_card_3892](tool-freeze_debit_card_3892.md).
- Check status later with [get_debit_dispute_status_7483](tool-get_debit_dispute_status_7483.md).

## Uncertainty
D031 does not state the tool's return fields or whether it creates a dispute immediately. Treat those as unstated; use the dispute-status tool to confirm the record.

## Evidence
- [D031](../sources/D031.html#s1)
- [D032](../sources/D032.html#s1)
- [D018 §Transaction Fields](../sources/D018.html#s3)
