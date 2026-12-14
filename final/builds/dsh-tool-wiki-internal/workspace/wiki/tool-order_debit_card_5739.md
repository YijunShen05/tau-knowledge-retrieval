# tool: order_debit_card_5739

**Category:** [Debit cards](tool-category-debit-cards.md) · **Type:** write (orders a card and may charge fees) · **Exact interface:** `order_debit_card_5739` — the source names the tool but does not give a formal argument list.

## Scope
Debit cards can be ordered only for **checking accounts** (personal or business). Savings accounts are not eligible ([D023](../sources/D023.html#s1)).

## Eligibility
1. Customer verified.
2. Account is a checking account (`account_type = 'checking'`).
3. Account status OPEN.
4. Account open at least **3 business days**, excluding weekends.
5. No more than **1 active debit card per checking account**.
6. Account minimum balance **$25** to cover potential fees.
7. Customer at least 18, verified using date of birth.
8. No pending debit card order for the same account (check `debit_cards` for `PENDING`).
9. Address on file is a valid **US domestic** address; international shipping is unavailable.

Source: [D023](../sources/D023.html#s1).

## Options and fees
| Delivery | Fee | Timing |
|---|---|---|
| STANDARD | Free | 7–10 business days |
| EXPEDITED | $15 | 3–5 business days |
| RUSH | $35 | 1–2 business days; may vary by account tier |

| Design | Fee |
|---|---|
| CLASSIC | $0 (default) |
| PREMIUM (metallic silver) | $10 one-time |
| CUSTOM (uploaded image, subject to approval) | $25 one-time; may vary by tier |

Source: [D023](../sources/D023.html#s1).

**Replacement orders:** D029 requires the agent to provide exact `delivery_fee` and `design_fee` amounts based on the account tier, and says all applicable fees are automatically charged to the linked checking account. Use [tool-operation-debit-card-replacement-tiers](tool-operation-debit-card-replacement-tiers.md) for the tier tables, then call this tool.

## Procedure
1. Verify identity.
2. Confirm the linked checking account.
3. Check all eligibility conditions.
4. Ask for delivery option and explain the fee.
5. Ask for card design and explain the fee.
6. Confirm the mailing address.
7. Call `order_debit_card_5739`.
8. Tell the customer the expected delivery timeframe and applicable fees.

Source: [D023](../sources/D023.html#s1).

## Effects and failure modes
- Expedited/rush delivery fees are deducted automatically from the linked checking account.
- If the account lacks funds for delivery or design fees, the order fails.
- Customers can track shipment in the mobile app.
- The existing debit card, if any, remains active until the new card is activated.

Source: [D023](../sources/D023.html#s1).

## Disagreement to check — activation
D023 says new cards are **automatically activated upon first use with PIN entry**. D024 separately documents agent-driven activation with three tools and requires the card to be in `PENDING` status. Both are source-backed; do not silently pick one. See [tool-category-debit-cards](tool-category-debit-cards.md#activation-disagreement-to-check).

## Cross-links
- [get_debit_cards_by_account_id_7823](tool-get_debit_cards_by_account_id_7823.md) — check existing/pending cards.
- [activate_debit_card_8291](tool-activate_debit_card_8291.md) / [8292](tool-activate_debit_card_8292.md) / [8293](tool-activate_debit_card_8293.md).
- [tool-operation-debit-card-replacement-tiers](tool-operation-debit-card-replacement-tiers.md).

## Evidence
- [D023](../sources/D023.html#s1)
- [D029](../sources/D029.html#s1)
