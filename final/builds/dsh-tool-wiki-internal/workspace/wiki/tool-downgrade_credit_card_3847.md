# tool: downgrade_credit_card_3847

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** write (downgrades the card product) · **Exact interface:** `downgrade_credit_card_3847(credit_card_account_id, user_id, target_card_type)`

## When to offer
1. Retention: customer wants to close over an annual fee and has **less than 2 years** tenure, so is not eligible for an annual-fee waiver.
2. Customer explicitly asks to downgrade to avoid annual fees.

Source: [D461 §When to Offer a Downgrade](../sources/D461.html#s1).

## Target options
- Personal: `Bronze Rewards Card`.
- Business: `Business Bronze Rewards Card`.

Only downgrade within the same category (personal → personal; business → business). Source: [D461 §Available No-Annual-Fee Card Options](../sources/D461.html#s2).

## Procedure
1. Verify identity.
2. Confirm the customer wants to proceed and understands the benefit changes.
3. Explain that account history and credit line are preserved; rewards rates/benefits change to the new tier.
4. Call `downgrade_credit_card_3847` with `credit_card_account_id`, `user_id`, `target_card_type`.

Source: [D461 §Downgrade Process](../sources/D461.html#s3).

## Result
- Credit limit, account number and account history preserved.
- Unredeemed points transfer at the same value.
- Downgrade takes effect immediately; the customer keeps using the existing physical card until the new card arrives, typically within several business days.
- A recently paid annual fee may be eligible for a prorated refund.

Source: [D461 §Important Notes](../sources/D461.html#s4).

## Evidence
- [D461 §Downgrade Process](../sources/D461.html#s3)
- [D461 §Important Notes](../sources/D461.html#s4)
