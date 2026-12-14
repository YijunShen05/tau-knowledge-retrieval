# Credit card disputes and rewards corrections

**Scope:** credit card transaction disputes, provisional-credit eligibility, dispute history, statement credits, cash-back disputes and rewards corrections.

## Workflow
1. Review the customer's dispute history with [get_user_dispute_history_7291](tool-get_user_dispute_history_7291.md).
2. Determine provisional-credit eligibility with [tool-operation-credit-card-provisional-credit](tool-operation-credit-card-provisional-credit.md).
3. File with [file_credit_card_transaction_dispute_4829](tool-file_credit_card_transaction_dispute_4829.md). Unlock the discoverable tool first.
4. If the card is cancelled and reissued, use [order_replacement_credit_card_7291](tool-order_replacement_credit_card_7291.md).
5. For resolved cash-back disputes, apply corrected rewards with [update_transaction_rewards_3847](tool-update_transaction_rewards_3847.md); the correction workflow is [tool-operation-cash-back-correction](tool-operation-cash-back-correction.md).
6. For account credits, use [apply_statement_credit_8472](tool-apply_statement_credit_8472.md).

## Related references
- [tool-category-credit-cards](tool-category-credit-cards.md) — replacement, closure, CLI and retention.
- [tool-submit_cash_back_dispute_0589](tool-submit_cash_back_dispute_0589.md) — user-run cash-back dispute submission.
- [tool-get_credit_card_accounts_by_user](tool-get_credit_card_accounts_by_user.md) — account lookup.

## Evidence
- [D481 §Process Summary](../sources/D481.html#s1)
- [D482 §Eligibility Criteria](../sources/D482.html#s2)
- [D483 §Summary](../sources/D483.html#s1)
- [D484 §Purpose](../sources/D484.html#s1)
