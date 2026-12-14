# Operation: lost or stolen debit card cross-product security check

**Operation type:** security handoff / proactive protection. **Tool named for the credit-card check:** `get_credit_card_accounts_by_user` ([D030 §How to Check for Credit Cards](../sources/D030.html#s3)). No dedicated "offer credit card protection" tool is named.

## Procedure
1. Complete the standard debit card freeze/close procedure. Use [freeze_debit_card_3892](tool-freeze_debit_card_3892.md) or [close_debit_card_4721](tool-close_debit_card_4721.md) as appropriate ([D030 §Required Security Check](../sources/D030.html#s2)).
2. Check whether the customer has any Rho-Bank credit cards with [get_credit_card_accounts_by_user](tool-get_credit_card_accounts_by_user.md) ([D030 §How to Check for Credit Cards](../sources/D030.html#s3)).
3. If yes, tell the customer you noticed the credit card, ask whether it was also in the lost/stolen wallet, and offer a replacement with a new card number ([D030 §Offering Credit Card Protection](../sources/D030.html#s4)).
4. If the customer declines, note in the account that the offer was made ([D030 §Offering Credit Card Protection](../sources/D030.html#s4)).
5. If accepted, use [order_replacement_credit_card_7291](tool-order_replacement_credit_card_7291.md) under its eligibility and shipping rules.

## Why
Wallet loss often involves multiple cards; customers may forget credit cards until fraudulent charges appear ([D030 §Why This Matters](../sources/D030.html#s5)).

## Evidence
- [D030 §Required Security Check](../sources/D030.html#s2)
- [D030 §Agent Script Example](../sources/D030.html#s6)
