# Operation: debit card replacement limits and fees by tier

**Operation type:** eligibility / fee determination. **Exact tool name for ordering:** `order_debit_card_5739` ([D029](../sources/D029.html#s1)); no separate replacement-only tool is named.

## Before ordering
1. Look up the account's cards with [get_debit_cards_by_account_id_7823](tool-get_debit_cards_by_account_id_7823.md).
2. Count cards with `issue_reason` lost, stolen, fraud or damaged issued in the last 12 months. `new_account`, `first_card`, `expired`, `upgrade` and `bank_reissue` do **not** count ([D029](../sources/D029.html#s1)).
3. Apply the tier rule below.
4. Tell the customer that all applicable fees are automatically charged to the linked checking account before placing the order ([D029](../sources/D029.html#s1)).
5. Call [order_debit_card_5739](tool-order_debit_card_5739.md) with the exact `delivery_fee` and `design_fee` amounts required by D029. D029 says these exact amounts must be provided.

## Replacement limits and shipping
| Tier | Rolling 12-month limit | Waiting period | Shipping / excess rules |
|---|---|---|---|
| Entry | 2 | 48 hours after closure | Standard only, `delivery_fee: $0`; over limit: wait for oldest to age out **or** pay $25 excess replacement fee |
| Mid | 3 | None | Standard `$0` or expedited `$15`; over limit: wait **or** pay $15 excess |
| Premium | 5 | None | Free expedited on all replacements (`$0` standard and expedited); rush `$35`; over limit: wait only (no fee option) |
| Elite | Unlimited | None | Complimentary standard, expedited and rush (`$0`); priority processing same business day if ordered before 2pm EST |

Source: [D029](../sources/D029.html#s1).

## Design fees
| Tier | CLASSIC | PREMIUM | CUSTOM |
|---|---|---|---|
| Entry | $0 | $10 | $25 |
| Mid | $0 | $10 | $25 |
| Premium | $0 | $0 | $15 |
| Elite | $0 | $0 | $0 |

Source: [D029](../sources/D029.html#s1).

## Scope caution
These tier rules are specific to **replacement** orders. The general ordering page in D023 lists standard/expedited/rush and design fees without the tier variation; do not apply the D023 amounts when D029 supplies a tier-specific amount.

## Evidence
- [D029](../sources/D029.html#s1)
- [D023](../sources/D023.html#s1)
