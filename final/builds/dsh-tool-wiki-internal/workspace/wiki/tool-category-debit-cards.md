# Debit card operations

**Scope:** ordering, activating, closing, freezing, PIN management, card lookup, replacement policy, lost/stolen handling, security alerts, limit increases and PIN-lock review.

## Lifecycle map
| Stage | Page | Notes |
|---|---|---|
| Order | [order_debit_card_5739](tool-order_debit_card_5739.md) | Checking accounts only; exact delivery/design fees apply. |
| Choose replacement policy | [tool-operation-debit-card-replacement-tiers](tool-operation-debit-card-replacement-tiers.md) | Tier limits, waiting periods and fee amounts. |
| Activate new card | [activate_debit_card_8291](tool-activate_debit_card_8291.md) | `issue_reason` new_account/first_card. |
| Activate replacement | [activate_debit_card_8292](tool-activate_debit_card_8292.md) | `issue_reason` lost/stolen/fraud. |
| Activate reissued card | [activate_debit_card_8293](tool-activate_debit_card_8293.md) | `issue_reason` expired/damaged/upgrade/bank_reissue. |
| Look up cards | [get_debit_cards_by_account_id_7823](tool-get_debit_cards_by_account_id_7823.md) | Read-only; returns status and `issue_reason`. |
| Freeze / unfreeze | [freeze_debit_card_3892](tool-freeze_debit_card_3892.md) · [unfreeze_debit_card_3893](tool-unfreeze_debit_card_3893.md) | Temporary vs permanent. |
| Close | [close_debit_card_4721](tool-close_debit_card_4721.md) | Permanent; age and pending-item rules. |
| PIN | [reset_debit_card_pin_6284](tool-reset_debit_card_pin_6284.md) · [change_debit_card_pin_6285](tool-change_debit_card_pin_6285.md) | Forgot vs known current PIN. |
| Lost / stolen | [tool-operation-lost-stolen-cross-product](tool-operation-lost-stolen-cross-product.md) | Also check the customer's credit cards. |
| Security alert / velocity block | [clear_debit_card_fraud_alert_4892](tool-clear_debit_card_fraud_alert_4892.md) | Bank-initiated alerts cannot be cleared. |
| Temporary limit increase | [request_temporary_debit_card_limit_increase_8374](tool-request_temporary_debit_card_limit_increase_8374.md) | 24-hour increase, tier-independent eligibility. |
| PIN lock review | [tool-operation-pin-unlock-risk-review](tool-operation-pin-unlock-risk-review.md) | No exact unlock tool is named in the source. |

## Activation disagreement to check
D023 says new cards are automatically activated on first use with PIN entry, while D024 documents an agent-driven activation workflow with three tools and a PENDING-to-ACTIVE requirement. Both statements are preserved on [order_debit_card_5739](tool-order_debit_card_5739.md) and the activation pages; confirm which applies before advising the customer.

## Disputes
Debit transaction disputes, ATM disputes, provisional credit and recurring-payment blocking are grouped in [tool-category-debit-disputes](tool-category-debit-disputes.md).

## Evidence
- [D024 §IMPORTANT: Activation Tool Selection](../sources/D024.html#s2)
- [D026 §Freezing vs. Closing](../sources/D026.html#s2)
- [D028 §Common Use Cases](../sources/D028.html#s4)
