# tool: reset_debit_card_pin_6284

**Category:** [Debit cards](tool-category-debit-cards.md) · **Type:** write (sets a new PIN) · **Exact interface:** `reset_debit_card_pin_6284(card_id, last_4_digits, new_pin)`

## Use when
The customer **forgot** the current PIN ([D027 §PIN Reset Steps](../sources/D027.html#s4)). PIN-change reasons in the source are: forgot the current PIN, suspecting someone knows it, wanting a more memorable PIN, or periodic security practice ([D027 §Reasons for PIN Change](../sources/D027.html#s2)). If the customer knows the current PIN, use [change_debit_card_pin_6285](tool-change_debit_card_pin_6285.md).

## Requirements
1. Customer verified.
2. Customer owns the card.
3. Card is `ACTIVE` — cannot change PIN on `FROZEN`, `PENDING` or `CLOSED` cards.

Source: [D027 §Requirements](../sources/D027.html#s3).

## PIN validation
- Exactly 4 digits.
- Not sequential (e.g., 1234, 4321).
- Not all the same digit (e.g., 1111).
- Not the customer's birth year or birth month/day.

Source: [D027 §PIN Reset Steps](../sources/D027.html#s4). D024 lists only the sequential/repeating rules; D027 adds the birth-date restriction and applies here.

## Procedure
1. Verify identity using standard verification.
2. Ask the customer to confirm the last 4 digits of the card.
3. Ask for a new 4-digit PIN.
4. Validate the PIN against the rules.
5. Call `reset_debit_card_pin_6284` with `card_id`, `last_4_digits`, `new_pin`.
6. Confirm the PIN changed and is effective immediately.

Source: [D027 §PIN Reset Steps](../sources/D027.html#s4).

## Notes
- PIN changes take effect immediately.
- Three incorrect current-PIN attempts temporarily lock the card (applies to the change flow).
- The customer can also change a PIN at a Rho-Bank ATM.
- PINs are never displayed or read back.
- A frozen card must be unfrozen first.

Source: [D027 §Important Notes](../sources/D027.html#s6).

## Evidence
- [D027 §Requirements](../sources/D027.html#s3)
- [D027 §PIN Reset Steps](../sources/D027.html#s4)
