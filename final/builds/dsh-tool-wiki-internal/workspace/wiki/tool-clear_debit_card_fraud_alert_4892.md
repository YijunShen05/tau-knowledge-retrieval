# tool: clear_debit_card_fraud_alert_4892

**Category:** [Debit cards](tool-category-debit-cards.md) · **Type:** write (clears an alert or velocity block) · **Exact interface:** `clear_debit_card_fraud_alert_4892(card_id, reason)`

## Use
Clear a **customer-initiated** fraud alert or a velocity block after identity verification ([D038 §Tool](../sources/D038.html#s6)).

## Arguments
| Argument | Value |
|---|---|
| `card_id` | Debit card ID. |
| `reason` | `'customer_verified'` for a customer-initiated fraud alert; `'velocity_clear'` for a velocity block. |

Source: [D038 §Tool](../sources/D038.html#s6).

## Restrictions
- **Cannot clear bank-initiated fraud alerts.** An attempt returns an error; transfer to the security team.
- Always verify identity before clearing.
- Document why the alert/block was cleared in the interaction notes.

Source: [D038 §Tool](../sources/D038.html#s6).

## Clear vs escalate
Clear when identity is verified and:
- the fraud alert was customer-initiated and the customer confirms recent transactions are legitimate, or
- the customer gives a reasonable explanation for unusual activity (shopping spree, travel).

Escalate when:
- the alert is bank-initiated (the tool errors),
- the customer cannot verify identity,
- the customer reports transactions they did not make,
- you suspect the caller is not the account holder,
- the explanation is suspicious or inconsistent.

Source: [D038 §When to Clear vs. When to Escalate](../sources/D038.html#s7).

## Context
- Customer-initiated fraud alerts can be cleared by customer service after identity verification.
- Bank-initiated alerts require security-team review.
- Velocity blocks expire automatically after 30 minutes but can be cleared earlier after identity verification.

Source: [D038 §Fraud Alerts](../sources/D038.html#s3); [D038 §Velocity Blocks](../sources/D038.html#s4).

## Evidence
- [D038 §Tool](../sources/D038.html#s6)
- [D038 §When to Clear vs. When to Escalate](../sources/D038.html#s7)
