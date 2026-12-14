# tool: activate_debit_card_8293

**Category:** [Debit cards](tool-category-debit-cards.md) · **Type:** write (activates a debit card) · **Exact interface:** `activate_debit_card_8293` · **Applies to:** REISSUED cards

## Use only when
`issue_reason` is `'expired'`, `'damaged'`, `'upgrade'` or `'bank_reissue'` — expiration renewal, damaged card, design upgrade, or bank-initiated reissue ([D024 §IMPORTANT: Activation Tool Selection](../sources/D024.html#s2)). Using the wrong activation tool produces an error.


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


## Additional steps for reissued cards
- Tell the customer the old card remains active for **24 hours** as a grace period.
- Remind them to update recurring payments with the new card details if the card number changed.

Source: [D024 §Additional Steps for REISSUED Cards](../sources/D024.html#s7).

## Result
The reissued card is activated, with the old card active for 24 hours. This is the exception to the general rule that previous cards deactivate on activation ([D024 §Important Notes](../sources/D024.html#s8)).

## Evidence
- [D024 §IMPORTANT: Activation Tool Selection](../sources/D024.html#s2)
- [D024 §Additional Steps for REISSUED Cards](../sources/D024.html#s7)
