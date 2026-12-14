---
{"id": "feature-fdic-insurance-and-account-protection", "title": "FDIC insurance and account protection", "type": "feature", "aliases": []}
---

# FDIC insurance and account protection

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** How much of a high balance is insured?

Extended FDIC coverage through partner banks and related disclosures.

**Ask first:** Which savings product, and has the customer opted in to the partner-bank program?

## How to choose

- Extended FDIC coverage is opt-in and uses a network of partner banks; the customer receives disclosures identifying the institutions and allocation method.
- The source does not state a dollar coverage limit; do not assume a specific multiple of the standard limit.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Personal savings accounts](domain-personal-savings.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Platinum Savings Account](product-sav-platinum.md) | Extended FDIC insurance | Extended FDIC coverage through partner banks is available when the customer opts in and accepts the program disclosures. | Platinum Savings Account | Rule | [D666 §1](../sources/D666.html#s1) | `KU-SAV-PLATINUM-05` |

### [Personal credit cards](domain-personal-credit-cards.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Crypto-Cash Back Card](product-card-crypto.md) | Crypto redemption | Minimum 30 dollars in rewards; 1.25% conversion fee at redemption. | Crypto-Cash Back Card | Rule | [D494 §1](../sources/D494.html#s1) | `KU-CARD-CRYPTO-04` |

## Unresolved differences

- The source states that extended coverage uses partner banks but does not state a coverage amount.

## Products with documented rules

- [Platinum Savings Account](product-sav-platinum.md) — Elite
- [Crypto-Cash Back Card](product-card-crypto.md) — Crypto

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
