# Internal tool Wiki — index

Operational reference built only from the supplied internal articles. Each page cites the source section used. Source links use `../sources/Dxxx.html#sN`; audit records live in `../audit/`.

All Wiki pages use lowercase flat `tool-*.md` filenames. `tool-category-*.md` and `tool-operation-*.md` are navigation/workflow pages, **not** literal tool identifiers; only names in the lookup table below are documented interfaces.

## Start by category
- [Bank account operations](tool-category-bank-accounts.md)
- [Credit card account operations](tool-category-credit-cards.md)
- [Credit card disputes and rewards corrections](tool-category-credit-disputes.md)
- [Debit card operations](tool-category-debit-cards.md)
- [Debit card disputes and transaction controls](tool-category-debit-disputes.md)
- [Service protocols, escalations and referrals](tool-category-service-protocols.md)

## Operation entries with no exact tool identifier
These procedures name no tool for the decision/action, or only name an adjacent transfer/logging tool. The exact interface name is marked unknown on the page; do not invent one.
- [Operation: recommend a business account under a promotion](tool-operation-account-recommendation.md)
- [Operation: checking-account referral eligibility and status](tool-operation-checking-referral-program.md)
- [Operation: debit card provisional-credit determination](tool-operation-debit-provisional-credit.md)
- [Operation: credit card provisional-credit eligibility](tool-operation-credit-card-provisional-credit.md)
- [Operation: PIN-lock fraud risk review](tool-operation-pin-unlock-risk-review.md)
- [Operation: direct deposit delay inquiry](tool-operation-direct-deposit-inquiry.md)
- [Operation: account recovery with a bypass code](tool-operation-account-recovery-bypass.md)

## Other operation and decision entries
- [Operation: ATM dispute special procedures](tool-operation-atm-dispute.md)
- [Operation: apply corrections after a resolved cash-back dispute](tool-operation-cash-back-correction.md)
- [Operation: credit card retention before closure](tool-operation-credit-card-retention.md)
- [Operation: credit limit increase (CLI) workflow](tool-operation-credit-limit-increase.md)
- [Operation: debit card replacement limits and fees by tier](tool-operation-debit-card-replacement-tiers.md)
- [Operation: 11/13 backend incident transfer sequence](tool-operation-incident-1113-transfer.md)
- [Operation: 11/14 erroneous credit-bureau reporting incident](tool-operation-incident-1114-credit-bureau.md)
- [Operation: lost or stolen debit card cross-product security check](tool-operation-lost-stolen-cross-product.md)
- [Operation: recurring payment dispute vs future-payment block](tool-operation-recurring-payments.md)

## Look up a documented literal tool name
| Literal tool name | What it does | Page |
|---|---|---|
| `activate_debit_card_8291` | Activate a NEW debit card (new_account/first_card). | [tool-activate_debit_card_8291](tool-activate_debit_card_8291.md) |
| `activate_debit_card_8292` | Activate a REPLACEMENT debit card (lost/stolen/fraud). | [tool-activate_debit_card_8292](tool-activate_debit_card_8292.md) |
| `activate_debit_card_8293` | Activate a REISSUED debit card (expired/damaged/upgrade/bank_reissue). | [tool-activate_debit_card_8293](tool-activate_debit_card_8293.md) |
| `apply_checking_account_credit_5829` | Credit a checking account for a missing rebate or fee mischarge. | [tool-apply_checking_account_credit_5829](tool-apply_checking_account_credit_5829.md) |
| `apply_credit_card_account_flag_6147` | Apply the annual-fee-waived flag for a long-tenured retention case. | [tool-apply_credit_card_account_flag_6147](tool-apply_credit_card_account_flag_6147.md) |
| `apply_savings_account_credit_6831` | Credit a savings account for interest correction, fee refund or goodwill. | [tool-apply_savings_account_credit_6831](tool-apply_savings_account_credit_6831.md) |
| `apply_statement_credit_8472` | Apply a statement credit to a credit card account. | [tool-apply_statement_credit_8472](tool-apply_statement_credit_8472.md) |
| `approve_credit_limit_increase_5847` | Approve and set a new total credit limit. | [tool-approve_credit_limit_increase_5847](tool-approve_credit_limit_increase_5847.md) |
| `call_discoverable_agent_tool` | Invoke an unlocked discoverable agent tool. | [tool-call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md) |
| `change_debit_card_pin_6285` | Change a PIN when the customer knows the current PIN. | [tool-change_debit_card_pin_6285](tool-change_debit_card_pin_6285.md) |
| `clear_debit_card_fraud_alert_4892` | Clear a customer-initiated fraud alert or velocity block. | [tool-clear_debit_card_fraud_alert_4892](tool-clear_debit_card_fraud_alert_4892.md) |
| `close_bank_account_7392` | Close a personal or business checking/savings account. | [tool-close_bank_account_7392](tool-close_bank_account_7392.md) |
| `close_credit_card_account_7834` | Close a credit card account after eligibility checks. | [tool-close_credit_card_account_7834](tool-close_credit_card_account_7834.md) |
| `close_debit_card_4721` | Permanently close/cancel a debit card. | [tool-close_debit_card_4721](tool-close_debit_card_4721.md) |
| `deny_credit_limit_increase_5848` | Record a credit-limit-increase denial with a reason. | [tool-deny_credit_limit_increase_5848](tool-deny_credit_limit_increase_5848.md) |
| `downgrade_credit_card_3847` | Downgrade a card to a no-annual-fee product. | [tool-downgrade_credit_card_3847](tool-downgrade_credit_card_3847.md) |
| `emergency_credit_bureau_incident_transfer_1114` | Emergency escalation for the 11/14 credit-bureau incident. | [tool-emergency_credit_bureau_incident_transfer_1114](tool-emergency_credit_bureau_incident_transfer_1114.md) |
| `file_credit_card_transaction_dispute_4829` | File a credit card transaction dispute (discoverable). | [tool-file_credit_card_transaction_dispute_4829](tool-file_credit_card_transaction_dispute_4829.md) |
| `file_debit_card_transaction_dispute_6281` | File a debit card transaction dispute with card-action metadata. | [tool-file_debit_card_transaction_dispute_6281](tool-file_debit_card_transaction_dispute_6281.md) |
| `freeze_debit_card_3892` | Temporarily freeze an ACTIVE debit card. | [tool-freeze_debit_card_3892](tool-freeze_debit_card_3892.md) |
| `get_all_user_accounts_by_user_id_3847` | Read all bank accounts and balances for a user. | [tool-get_all_user_accounts_by_user_id_3847](tool-get_all_user_accounts_by_user_id_3847.md) |
| `get_atm_deposit_images_8473` | Read ATM deposit images for a deposit-not-credited claim. | [tool-get_atm_deposit_images_8473](tool-get_atm_deposit_images_8473.md) |
| `get_bank_account_transactions_9173` | Read a bank account transaction history. | [tool-get_bank_account_transactions_9173](tool-get_bank_account_transactions_9173.md) |
| `get_closure_reason_history_8293` | Read prior credit-card closure reasons for retention abuse checks. | [tool-get_closure_reason_history_8293](tool-get_closure_reason_history_8293.md) |
| `get_credit_card_accounts_by_user` | Read a user's credit card accounts (active and closed). | [tool-get_credit_card_accounts_by_user](tool-get_credit_card_accounts_by_user.md) |
| `get_credit_limit_increase_history_4829` | Read prior CLI requests for cooldown checks. | [tool-get_credit_limit_increase_history_4829](tool-get_credit_limit_increase_history_4829.md) |
| `get_debit_cards_by_account_id_7823` | Read debit cards for a checking account. | [tool-get_debit_cards_by_account_id_7823](tool-get_debit_cards_by_account_id_7823.md) |
| `get_debit_dispute_status_7483` | Read debit dispute status and provisional-credit fields. | [tool-get_debit_dispute_status_7483](tool-get_debit_dispute_status_7483.md) |
| `get_payment_history_6183` | Read payment history for a CLI request. | [tool-get_payment_history_6183](tool-get_payment_history_6183.md) |
| `get_pending_replacement_orders_5765` | Read pending credit-card replacement orders before closure. | [tool-get_pending_replacement_orders_5765](tool-get_pending_replacement_orders_5765.md) |
| `get_referral_link` | User-run referral link generation. | [tool-get_referral_link](tool-get_referral_link.md) |
| `get_user_dispute_history_7291` | Read a user's credit card dispute history. | [tool-get_user_dispute_history_7291](tool-get_user_dispute_history_7291.md) |
| `initial_transfer_to_human_agent_0218` | Preliminary transfer (purchase-decline requests 1-3; 11/13 incident request 2). | [tool-initial_transfer_to_human_agent_0218](tool-initial_transfer_to_human_agent_0218.md) |
| `initial_transfer_to_human_agent_1822` | Preliminary transfer (11/13 incident request 1). | [tool-initial_transfer_to_human_agent_1822](tool-initial_transfer_to_human_agent_1822.md) |
| `log_credit_card_closure_reason_4521` | Log one of seven credit-card closure reasons. | [tool-log_credit_card_closure_reason_4521](tool-log_credit_card_closure_reason_4521.md) |
| `log_verification` | Log identity verification, including bypass-code field entries. | [tool-log_verification](tool-log_verification.md) |
| `open_bank_account_4821` | Open a personal/business checking or savings account. | [tool-open_bank_account_4821](tool-open_bank_account_4821.md) |
| `order_debit_card_5739` | Order a debit card for a checking account. | [tool-order_debit_card_5739](tool-order_debit_card_5739.md) |
| `order_replacement_credit_card_7291` | Order a credit-card replacement (discoverable). | [tool-order_replacement_credit_card_7291](tool-order_replacement_credit_card_7291.md) |
| `pay_credit_card_from_checking_9182` | Pay a credit card from a checking account (discoverable). | [tool-pay_credit_card_from_checking_9182](tool-pay_credit_card_from_checking_9182.md) |
| `request_temporary_debit_card_limit_increase_8374` | Request a 24-hour ATM/purchase limit increase. | [tool-request_temporary_debit_card_limit_increase_8374](tool-request_temporary_debit_card_limit_increase_8374.md) |
| `reset_debit_card_pin_6284` | Reset a forgotten debit-card PIN. | [tool-reset_debit_card_pin_6284](tool-reset_debit_card_pin_6284.md) |
| `set_debit_card_recurring_block_7382` | Block or unblock all future recurring charges on a card. | [tool-set_debit_card_recurring_block_7382](tool-set_debit_card_recurring_block_7382.md) |
| `submit_cash_back_dispute_0589` | User-run cash-back dispute submission. | [tool-submit_cash_back_dispute_0589](tool-submit_cash_back_dispute_0589.md) |
| `submit_credit_limit_increase_request_7392` | Create the formal CLI request before eligibility checks. | [tool-submit_credit_limit_increase_request_7392](tool-submit_credit_limit_increase_request_7392.md) |
| `submit_interest_discrepancy_report_7294` | Submit a savings interest discrepancy report to the backend. | [tool-submit_interest_discrepancy_report_7294](tool-submit_interest_discrepancy_report_7294.md) |
| `transfer_funds_between_bank_accounts_7291` | Move funds between the customer's bank accounts. | [tool-transfer_funds_between_bank_accounts_7291](tool-transfer_funds_between_bank_accounts_7291.md) |
| `transfer_to_human_agents` | Regular human-agent transfer with tiered reason codes. | [tool-transfer_to_human_agents](tool-transfer_to_human_agents.md) |
| `unfreeze_debit_card_3893` | Unfreeze a FROZEN debit card. | [tool-unfreeze_debit_card_3893](tool-unfreeze_debit_card_3893.md) |
| `unlock_discoverable_agent_tool` | Unlock a discoverable agent tool for the session. | [tool-unlock_discoverable_agent_tool](tool-unlock_discoverable_agent_tool.md) |
| `update_transaction_rewards_3847` | Correct rewards on a resolved cash-back transaction (discoverable). | [tool-update_transaction_rewards_3847](tool-update_transaction_rewards_3847.md) |

## Cross-cutting rule: discoverable tools
Some tools must be unlocked before invocation. Start at [unlock_discoverable_agent_tool](tool-unlock_discoverable_agent_tool.md), then [call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md). The individual tool page carries its own argument schema and preconditions.

## How to use this Wiki before an action
1. Open the category page for the operational intent.
2. Open the exact tool page; read **When to use**, **Preconditions/arguments**, and **Result/follow-up**.
3. Use the cross-links to move from a prerequisite read to the write and then to any documented confirmation or status check.
4. If a page says a field, argument or tool name is unstated, do not infer it from product vocabulary.

## Audit
- `../audit/coverage.json` — disposition for every supplied D-number.
- `../audit/contracts.jsonl` — every cited literal tool identifier with an exact source quote.

## Entry page
- [tool-index.md](tool-index.md) — this index.
