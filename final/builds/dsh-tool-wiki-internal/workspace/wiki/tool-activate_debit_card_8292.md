# tool: activate_debit_card_8292

**Category:** [Debit cards](tool-category-debit-cards.md) · **Type:** write (activates a debit card) · **Exact interface:** `activate_debit_card_8292` · **Applies to:** REPLACEMENT cards

## Use only when
`issue_reason` is `'lost'`, `'stolen'` or `'fraud'` — a replacement for a lost/stolen/fraud card ([D024 §IMPORTANT: Activation Tool Selection](../sources/D024.html#s2)). Using the wrong activation tool produces an error.


## Activation requirements — all apply
1. Customer verified.
2. Customer has the physical card.
3. Card is in `PENDING` status, not already `ACTIVE`.
4. Linked checking account is still `OPEN`.
5. Card is not expired (check `expiration_date`).

Source: [D024 §Activation Requirements](../sources/D024.html#s3).

## Information collected
- Last 4 digits of the card number.
- Expiration date in MM/YY.
- 3-digit CVV on the back.
- A new 4-digit PIN, exactly 4 digits, not sequential (e.g., 1234) and not repeating (e.g., 1111).

Source: [D024 §Required Information from Customer](../sources/D024.html#s4); [D024 §Activation Steps](../sources/D024.html#s5).

## Procedure
1. Verify identity.
2. Look up the card in `debit_cards` and read `issue_reason` to select the correct activation tool.
3. Collect last 4 digits, expiration and CVV.
4. Verify the card details match the customer's account.
5. Have the customer set a valid 4-digit PIN.
6. Call the activation tool for the issue reason.
7. Confirm activation success.

Source: [D024 §Activation Steps](../sources/D024.html#s5).

## Interface uncertainty
D024 does **not** give a formal argument list for the activation tools. The data above is what the procedure collects; do not invent parameter names or assume the PIN is passed in a particular field.


## Additional steps for replacement cards
After activation:
- Remind the customer to review recent transactions for unauthorized charges.
- Ask whether they noticed suspicious activity.
- If fraud was suspected, recommend changing the online banking password.

Source: [D024 §Additional Steps for REPLACEMENT Cards](../sources/D024.html#s6).

## Result
The replacement card is activated; previous cards linked to the same account are automatically deactivated except for reissued cards with a 24-hour grace period ([D024 §Important Notes](../sources/D024.html#s8)).

## Evidence
- [D024 §IMPORTANT: Activation Tool Selection](../sources/D024.html#s2)
- [D024 §Additional Steps for REPLACEMENT Cards](../sources/D024.html#s6)
