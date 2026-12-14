# Operation: credit card provisional-credit eligibility

**Operation type:** eligibility decision. **Exact tool name:** unknown — D482 names no provisional-credit issuance tool. The determination is passed into [file_credit_card_transaction_dispute_4829](tool-file_credit_card_transaction_dispute_4829.md) as `eligible_for_provisional_credit`.

## Eligible — all five must be true
1. **Account standing:** credit card account open at least 60 days.
2. **Dispute reason:** one of
   - `unauthorized_fraudulent_charge`
   - `duplicate_charge`
   - `goods_services_not_received` — only when the purchase was made more than 30 days ago
3. **Amount:** at least $25.00 and no more than the card tier's maximum.
4. **Previous disputes:** no more than 2 disputes in the past 12 months.
5. **Contacted merchant:** for non-fraud disputes (anything other than `unauthorized_fraudulent_charge`), the customer must have attempted resolution with the merchant first.

Source: [D482 §Eligibility Criteria](../sources/D482.html#s2).

## Maximum provisional credit by tier
| Tier | Cards | Maximum |
|---|---|---|
| Entry | Bronze Rewards, EcoCard, Business Bronze Rewards, Crypto-Cash Back | $2,500.00 |
| Mid | Silver Rewards, Business Silver Rewards, Green Rewards, Silver Zoom | $5,000.00 |
| Premium | Gold Rewards, Business Gold Rewards | $10,000.00 |
| Elite | Platinum Rewards, Business Platinum Rewards | $15,000.00 |
| Invitation | Diamond Elite | $25,000.00 |

Source: [D482 §Maximum Provisional Credit Limits by Card Tier](../sources/D482.html#s3).

## Not eligible
- Account under 60 days old.
- Reason is `incorrect_amount`, `goods_services_not_as_described`, `canceled_subscription_still_charging` or `refund_never_processed`.
- Transaction under $25.00 or above the tier maximum.
- Non-fraud dispute where the customer did not contact the merchant.
- `goods_services_not_received` where the purchase was within the last 30 days.

Source: [D482 §NOT Eligible Scenarios](../sources/D482.html#s4).

## Evidence
- [D482 §Overview](../sources/D482.html#s1)
- [D482 §Eligibility Criteria](../sources/D482.html#s2)
