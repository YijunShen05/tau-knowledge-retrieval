# tool: change_debit_card_pin_6285

**Category:** [Debit cards](tool-category-debit-cards.md) · **Type:** write (changes a PIN) · **Exact interface:** `change_debit_card_pin_6285(card_id, current_pin, new_pin)`

## Use when
The customer **knows** the current PIN and wants to change it ([D027 §PIN Change Steps](../sources/D027.html#s5)). If the PIN is forgotten, use [reset_debit_card_pin_6284](tool-reset_debit_card_pin_6284.md).

## Requirements and validation
- Customer verified; customer owns the card; card `ACTIVE` ([D027 §Requirements](../sources/D027.html#s3)).
- New PIN: exactly 4 digits; not sequential; not all the same digit; not the customer's birth year or birth month/day ([D027 §PIN Change Steps](../sources/D027.html#s5)).

## Procedure
1. Verify identity.
2. Ask the customer to confirm their **current PIN** for additional security.
3. Ask for a new 4-digit PIN.
4. Validate the new PIN.
5. Call `change_debit_card_pin_6285` with `card_id`, `current_pin`, `new_pin`.
6. Confirm the PIN changed.

Source: [D027 §PIN Change Steps](../sources/D027.html#s5).

## Constraint
Three incorrect current-PIN entries temporarily lock the card ([D027 §Important Notes](../sources/D027.html#s6)). If the card is frozen, unfreeze with [unfreeze_debit_card_3893](tool-unfreeze_debit_card_3893.md) first.

## Evidence
- [D027 §PIN Change Steps](../sources/D027.html#s5)
- [D027 §Important Notes](../sources/D027.html#s6)
