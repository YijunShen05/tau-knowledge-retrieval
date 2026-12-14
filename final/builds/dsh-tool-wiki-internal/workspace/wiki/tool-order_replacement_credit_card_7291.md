# tool: order_replacement_credit_card_7291

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** write (orders a replacement card) · **Exact interface:** discoverable tool named `order_replacement_credit_card_7291`.

## Before ordering
1. Verify identity.
2. Look up the customer's credit card account.
3. Confirm the shipping address, including unit/suite.
4. Ask for the replacement reason and record exactly one: `fraud_suspected`, `lost`, `stolen`, `damaged`, `expired`, `other`.
5. Ask whether they want expedited shipping and advise on tier fees.
6. Confirm replacement eligibility before proceeding. **Do not unlock or call the tool unless eligible.** If not eligible, explain next steps from the knowledge base.

Source: [D463 §Before you order](../sources/D463.html#s1).

## Shipping and fees
| Method | Timing | Fee |
|---|---|---|
| Standard | 7–10 business days | No fee |
| Expedited | 2–3 business days | Entry (Bronze Rewards, EcoCard, Business Bronze): $15.00; Mid (Silver Rewards, Business Silver, Green Rewards, Silver Zoom): $10.00; Premium and above (Gold, Platinum, Diamond Elite): $0.00 |

For `fraud_suspected` or `stolen`, strongly recommend expedited shipping and remind the customer to review recent transactions ([D463 §Shipping selection](../sources/D463.html#s2)).

## Tool workflow
1. Unlock with [unlock_discoverable_agent_tool](tool-unlock_discoverable_agent_tool.md), tool name `order_replacement_credit_card_7291`.
2. Call via [call_discoverable_agent_tool](tool-call_discoverable_agent_tool.md) with:
   - customer credit card account identifier (e.g., `account_id` or `card_id` from the account lookup),
   - reason,
   - `Shipping_address`,
   - `Shipping_speed` (`standard` or `expedited`),
   - `Expedited_fee_acknowledgement` (customer consent if a fee applies),
   - `Notes` (e.g., travel dates, fraud report reference, delivery instructions).

Source: [D463 §Tool workflow](../sources/D463.html#s3).

## After submitting
- The old card is automatically cancelled for security and stops working for new purchases.
- Communicate the delivery window: standard 7–10 business days; expedited 2–3 business days.
- Tell the customer to watch for email notifications at order placement and shipment.
- For fraud/stolen, remind them to review recent transactions and dispute unauthorized charges.
- Document the interaction and replacement details.

Source: [D463 §After you submit the order](../sources/D463.html#s4).

## Interface uncertainty
The source describes the fields by descriptive labels rather than a formal function signature; preserve the labels above and do not assume additional parameter names.

## Evidence
- [D463 §Before you order](../sources/D463.html#s1)
- [D463 §Tool workflow](../sources/D463.html#s3)
- [D467 §Interpreting Results](../sources/D467.html#s6)
- [D481 §Tool Arguments](../sources/D481.html#s2)
