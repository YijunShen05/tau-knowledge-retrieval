# tool: unfreeze_debit_card_3893

**Category:** [Debit cards](tool-category-debit-cards.md) · **Type:** write (removes a temporary lock) · **Exact interface:** `unfreeze_debit_card_3893(card_id)`

## Requirements
1. Customer verified.
2. Customer owns the card.
3. Card currently `FROZEN`.
4. The linked checking account is still `OPEN`.

Source: [D026 §Unfreezing Requirements](../sources/D026.html#s6).

## Procedure
1. Verify identity.
2. Call `unfreeze_debit_card_3893` with `card_id`.
3. Confirm the card is active and ready to use immediately.

Source: [D026 §Unfreezing Steps](../sources/D026.html#s7).

## Cross-links
- [freeze_debit_card_3892](tool-freeze_debit_card_3892.md)
- [close_debit_card_4721](tool-close_debit_card_4721.md) — if the card is actually lost/stolen.

## Evidence
- [D026 §Unfreezing Requirements](../sources/D026.html#s6)
- [D026 §Unfreezing Steps](../sources/D026.html#s7)
