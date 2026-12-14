# tool: get_debit_cards_by_account_id_7823

**Category:** [Debit cards](tool-category-debit-cards.md) · **Type:** read-only lookup · **Exact interface:** `get_debit_cards_by_account_id_7823(account_id)`

## Use
Look up all debit cards associated with a specific **checking** account. `account_id` is the checking account ID ([D028 §Tool Usage](../sources/D028.html#s2)).

## Returned fields
`card_id`, `account_id`, `user_id`, `card_number_last_4`, `status` (`ACTIVE`, `PENDING`, `FROZEN`, `CLOSED`), `issue_reason` (`new_account`, `first_card`, `lost`, `stolen`, `fraud`, `expired`, `damaged`, `upgrade`, `bank_reissue`), `expiration_date`, `date_issued`, `card_design` (`CLASSIC`, `PREMIUM`, `CUSTOM`), `daily_purchase_limit`, `daily_atm_limit`.

Source: [D028 §Debit Card Fields Returned](../sources/D028.html#s3).

## Common uses
1. Before ordering: check for an active or pending card.
2. Before activation: read `issue_reason` to select the correct activation tool.
3. Before freeze/unfreeze: verify existence and status.
4. Before closing: confirm `card_id` and status.
5. Customer inquiries.

Source: [D028 §Common Use Cases](../sources/D028.html#s4).

## Constraints
- Only checking-account cards; savings accounts have no debit cards.
- Multiple cards may return, including old closed cards.
- Only last 4 digits are returned.
- No cards → empty list.

Source: [D028 §Important Notes](../sources/D028.html#s5).

## Cross-links
- [activate_debit_card_8291](tool-activate_debit_card_8291.md) / [8292](tool-activate_debit_card_8292.md) / [8293](tool-activate_debit_card_8293.md)
- [tool-operation-debit-card-replacement-tiers](tool-operation-debit-card-replacement-tiers.md)
- [close_debit_card_4721](tool-close_debit_card_4721.md)

## Evidence
- [D028 §Overview](../sources/D028.html#s1)
- [D028 §Tool Usage](../sources/D028.html#s2)
- [D028 §Debit Card Fields Returned](../sources/D028.html#s3)
