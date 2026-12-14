---
{"id": "feature-virtual-cards", "title": "Virtual cards", "type": "feature", "aliases": []}
---

# Virtual cards

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** How many virtual cards can I create and what limits apply?

Issuing, limiting, rotating and revoking virtual card numbers.

**Ask first:** Is this a business or personal virtual card, how many are active, and is the card single-use or multi-use?

## How to choose

- Business virtual cards allow up to 275 active cards and per-card limits to $150,000; personal virtual cards allow 60 active cards, a $25 annual fee and limits to $30,000.
- Single-use cards suit one-time purchases; multi-use cards suit subscriptions. Number rotation limits exposure.
- A virtual card is not a credit line; it draws on the underlying account and its limits.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Personal credit cards](domain-personal-credit-cards.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Platinum Rewards Card](product-card-platinum.md) | Virtual cards | Free virtual cards are included. | Platinum Rewards Card | Rule | [D527 §5](../sources/D527.html#s5) | `KU-CARD-PLATINUM-06` |
| [Crypto-Cash Back Card](product-card-crypto.md) | Virtual cards | Virtual card management is available. | Crypto-Cash Back Card | Rule | [D493 §2](../sources/D493.html#s2) | `KU-CARD-CRYPTO-05` |
| [Personal Virtual Card Management](product-card-virtual.md) | Active card limit | Up to 60 active virtual cards per account. | Personal Virtual Card Management | Rule | [D548 §1](../sources/D548.html#s1) | `KU-CARD-VIRTUAL-01` |
| [Personal Virtual Card Management](product-card-virtual.md) | Annual fee | $25.00 per year. | Personal Virtual Card Management | Rule | [D548 §1](../sources/D548.html#s1) | `KU-CARD-VIRTUAL-02` |
| [Personal Virtual Card Management](product-card-virtual.md) | Per-card limits | Set limits between $55 and $30,000, with a transaction, daily or monthly reset period. | Personal Virtual Card Management | Rule | [D551 §2](../sources/D551.html#s2) | `KU-CARD-VIRTUAL-03` |
| [Personal Virtual Card Management](product-card-virtual.md) | Alerts | Alert history is available for unusual activity. | Personal Virtual Card Management | Rule | [D555 §4](../sources/D555.html#s4) | `KU-CARD-VIRTUAL-04` |

### [Business credit cards](domain-business-credit-cards.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Business Virtual Card Management](product-bcard-virtual.md) | Active card limit | Up to 275 active virtual cards per account. | Business Virtual Card Management | Rule | [D196 §1](../sources/D196.html#s1) | `KU-BCARD-VIRTUAL-01` |
| [Business Virtual Card Management](product-bcard-virtual.md) | Per-card spending limits | Set per-card limits between $55 and $150,000, with transaction, daily or monthly reset periods. | Business Virtual Card Management | Rule | [D199 §1](../sources/D199.html#s1) | `KU-BCARD-VIRTUAL-02` |
| [Business Virtual Card Management](product-bcard-virtual.md) | Security controls | Virtual numbers can auto-rotate monthly; single-use and multi-use cards serve different risk profiles. | Business Virtual Card Management | Rule | [D202 §1](../sources/D202.html#s1) | `KU-BCARD-VIRTUAL-04` |
| [Business Virtual Card Management](product-bcard-virtual.md) | Expense-tool integrations | Supported connections are capped at 12 platforms. | Business Virtual Card Management | Rule | [D205 §3](../sources/D205.html#s3) | `KU-BCARD-VIRTUAL-05` |

## Cross-product rules and exceptions

- **Virtual card security and rotation.** Virtual cards isolate merchant exposure. Numbers can auto-refresh on a schedule (configurable monthly), single-use cards suit one-time purchases, and multi-use cards suit subscriptions that still need periodic refresh. Applies to: Virtual card programs. ([D202 §1](../sources/D202.html#s1); `KU-POL-066`)
- **One-time virtual cards.** A one-time virtual card can be enabled and used for a single authorization; after one successful authorization it cannot be reused. If the transaction fails, generate a new card. Applies to: Virtual card programs. ([D552 §1](../sources/D552.html#s1); `KU-POL-080`)
- **Virtual card revocation.** Immediate revocation disables a virtual card within 3 seconds. The rapid-response sequence is revoke, review alerts and transactions, then recreate access with a one-time card if needed. Applies to: Virtual card programs. ([D554 §1](../sources/D554.html#s1); `KU-POL-081`)

## Unresolved differences

- Business virtual cards: 275 active cards, limits to $150,000, 30 groups. Personal virtual cards: 60 active cards, $25 annual fee, limits to $30,000.

## Products with documented rules

- [Business Virtual Card Management](product-bcard-virtual.md) — Feature
- [Platinum Rewards Card](product-card-platinum.md) — Elite
- [Crypto-Cash Back Card](product-card-crypto.md) — Crypto
- [Personal Virtual Card Management](product-card-virtual.md) — Feature

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
