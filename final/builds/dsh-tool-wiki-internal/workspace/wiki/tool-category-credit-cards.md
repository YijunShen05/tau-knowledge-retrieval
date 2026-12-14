# Credit card account operations

**Scope:** credit card closure, retention, credit-limit increases, downgrades, payoff from checking, replacement orders, pending-order checks and account/credit adjustments.

## Account servicing map
| Need | Page |
|---|---|
| Close a credit card | [close_credit_card_account_7834](tool-close_credit_card_account_7834.md) |
| Try retention first | [tool-operation-credit-card-retention](tool-operation-credit-card-retention.md) |
| Check prior closure reasons | [get_closure_reason_history_8293](tool-get_closure_reason_history_8293.md) |
| Log closure reason | [log_credit_card_closure_reason_4521](tool-log_credit_card_closure_reason_4521.md) |
| Waive annual fee | [apply_credit_card_account_flag_6147](tool-apply_credit_card_account_flag_6147.md) |
| Downgrade card | [downgrade_credit_card_3847](tool-downgrade_credit_card_3847.md) |
| Credit-limit increase | [tool-operation-credit-limit-increase](tool-operation-credit-limit-increase.md) and its five tools |
| Pay card from checking | [pay_credit_card_from_checking_9182](tool-pay_credit_card_from_checking_9182.md) |
| Order replacement card | [order_replacement_credit_card_7291](tool-order_replacement_credit_card_7291.md) |
| Check pending replacement | [get_pending_replacement_orders_5765](tool-get_pending_replacement_orders_5765.md) |
| Find a customer's cards | [get_credit_card_accounts_by_user](tool-get_credit_card_accounts_by_user.md) |
| Apply statement credit | [apply_statement_credit_8472](tool-apply_statement_credit_8472.md) |

## Ordering constraint
Replacement orders and disputes interact: a pending replacement blocks closure ([D467 §Interpreting Results](../sources/D467.html#s6)), and a credit card dispute can be filed with `card_action` set to keep the card or cancel and reissue ([D481 §Tool Arguments](../sources/D481.html#s2)).

## Disputes
Credit card transaction disputes, provisional credit, dispute history and cash-back corrections are grouped in [tool-category-credit-disputes](tool-category-credit-disputes.md).

## Evidence
- [D455 §Closure Process](../sources/D455.html#s1)
- [D456 §Step 1: Verify Closure Eligibility](../sources/D456.html#s1)
- [D460 §Purpose](../sources/D460.html#s1)
