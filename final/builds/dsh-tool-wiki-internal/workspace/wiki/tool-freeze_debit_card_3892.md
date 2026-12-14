# tool: freeze_debit_card_3892

**Category:** [Debit cards](tool-category-debit-cards.md) · **Type:** write (temporary lock) · **Exact interface:** `freeze_debit_card_3892(card_id)`

## Use when
Temporarily locking a card the customer misplaced, while traveling, investigating suspicious activity, restricting spending, or controlling family use. For a confirmed lost/stolen card, recommend closing instead ([D026 §Reasons for Freezing](../sources/D026.html#s3); [D026 §Important Notes](../sources/D026.html#s8)).

## Requirements
1. Customer verified.
2. Customer owns the card.
3. Card currently `ACTIVE` — cannot freeze `PENDING`, `CLOSED` or already `FROZEN`.

Source: [D026 §Freezing Requirements](../sources/D026.html#s4).

## Procedure
1. Verify identity.
2. Ask why the customer wants to freeze.
3. Explain:
   - New transactions are declined while frozen.
   - Recurring payments/subscriptions are also declined.
   - Pending authorized transactions may still process.
   - The card can be unfrozen at any time by phone or mobile app.
4. Call `freeze_debit_card_3892` with `card_id`.
5. Confirm the freeze succeeded.

Source: [D026 §Freezing Steps](../sources/D026.html#s5).

## Constraints
- Freezing does not affect ATM access if the customer has the PIN; an ATM Block must be enabled separately through the mobile app.
- A frozen card not unfrozen within 90 days triggers a reminder notification.

Source: [D026 §Important Notes](../sources/D026.html#s8).

## Cross-links
- [unfreeze_debit_card_3893](tool-unfreeze_debit_card_3893.md)
- [close_debit_card_4721](tool-close_debit_card_4721.md)
- [reset_debit_card_pin_6284](tool-reset_debit_card_pin_6284.md) — a frozen card must be unfrozen before a PIN change.

## Evidence
- [D026 §Freezing vs. Closing](../sources/D026.html#s2)
- [D026 §Freezing Steps](../sources/D026.html#s5)
- [D031](../sources/D031.html#s1)
