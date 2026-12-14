---
{"id": "feature-overdraft-and-overdraft-protection", "title": "Overdraft and overdraft protection", "type": "feature", "aliases": []}
---

# Overdraft and overdraft protection

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** What happens when a payment exceeds the available balance?

Whether an account can go negative, what an overdraft costs, and linked-account transfers.

**Ask first:** Does this product permit overdraft at all, and is overdraft protection enabled on the account?

## How to choose

- Distinguish three things: the overdraft fee, the overdraft-protection transfer fee, and whether the account permits overdraft at all.
- Some accounts (Green checking) decline transactions above the available balance instead of transferring; a $0 overdraft fee there does not mean overdraft coverage exists.
- Regulation E requires customer opt-in for POS/ATM overdraft coverage on consumer accounts; business accounts may differ.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Personal checking accounts](domain-personal-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Blue Account](product-chk-blue.md) | Overdraft and protection fee | No overdraft fee; an optional overdraft-protection transfer from a linked account costs $12.50 each. | Blue Account | Rule | [D338 §3](../sources/D338.html#s3) | `KU-CHK-BLUE-04` |
| [Green Account (checking)](product-chk-green.md) | Overdraft policy | No overdraft coverage and no overdraft transfers; a charge above the available balance is declined and the transfer fee is $0.00. | Green Account (checking) | Rule | [D397 §1](../sources/D397.html#s1) | `KU-CHK-GREEN-03` |
| [Green Fee-Free Account](product-chk-green-fee-free.md) | Overdraft fee | $0.00. | Green Fee-Free Account | Rule | [D409 §1](../sources/D409.html#s1) | `KU-CHK-GREEN-FEE-FREE-03` |
| [Light Blue Account](product-chk-light-blue.md) | Overdraft and protection fee | Overdraft fee $0.00; linked-account overdraft-protection transfers $0.00. | Light Blue Account | Rule | [D414 §1](../sources/D414.html#s1) | `KU-CHK-LIGHT-BLUE-03` |
| [Light Green Account](product-chk-light-green.md) | Overdraft policy | No overdraft fee is charged. | Light Green Account | Rule | [D422 §3](../sources/D422.html#s3) | `KU-CHK-LIGHT-GREEN-04` |

### [Business checking accounts](domain-business-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Beige Business Checking](product-bchk-beige.md) | Overdraft fee | $0.00. | Beige Business Checking | Rule | [D048 §4](../sources/D048.html#s4) | `KU-BCHK-BEIGE-03` |
| [Cobalt Blue Business Checking](product-bchk-cobalt-blue.md) | Overdraft fee | $0.00. | Cobalt Blue Business Checking | Rule | [D061 §1](../sources/D061.html#s1) | `KU-BCHK-COBALT-BLUE-03` |
| [Hunter Green Business Checking](product-bchk-hunter-green.md) | Overdraft policy | $0.00 overdraft fee; a $2,000 spending-limit buffer may allow transactions above the available balance. | Hunter Green Business Checking | Rule | [D074 §1](../sources/D074.html#s1) | `KU-BCHK-HUNTER-GREEN-03` |
| [Lime Green Business Checking](product-bchk-lime-green.md) | Overdraft fee | $0.00. | Lime Green Business Checking | Rule | [D081 §3](../sources/D081.html#s3) | `KU-BCHK-LIME-GREEN-03` |
| [Navy Blue Business Checking](product-bchk-navy-blue.md) | Overdraft policy | $0.00 per-occurrence overdraft fee and $0.00 overdraft-protection transfer fee. | Navy Blue Business Checking | Rule | [D089 §2](../sources/D089.html#s2) | `KU-BCHK-NAVY-BLUE-03` |
| [Sky Blue Business Checking](product-bchk-sky-blue.md) | Overdraft fee | $0.00. | Sky Blue Business Checking | Rule | [D097 §2](../sources/D097.html#s2) | `KU-BCHK-SKY-BLUE-03` |
| [True Blue Business Checking](product-bchk-true-blue.md) | Overdraft fee | $25.00 per occurrence. | True Blue Business Checking | Rule | [D108 §3](../sources/D108.html#s3) | `KU-BCHK-TRUE-BLUE-03` |
| [World Blue Business Checking](product-bchk-world-blue.md) | Overdraft fee | $30.00 when the account goes negative. | World Blue Business Checking | Rule | [D119 §3](../sources/D119.html#s3) | `KU-BCHK-WORLD-BLUE-03` |

## Unresolved differences

- An overdraft fee of $0.00 does not mean overdraft coverage exists. Green checking declines the transaction; Blue charges $0 for the overdraft but $12.50 per protection transfer.

## Products with documented rules

- [Blue Account](product-chk-blue.md) — Mid
- [Green Account (checking)](product-chk-green.md) — Mid
- [Green Fee-Free Account](product-chk-green-fee-free.md) — Entry
- [Light Blue Account](product-chk-light-blue.md) — Entry
- [Light Green Account](product-chk-light-green.md) — Teen
- [Beige Business Checking](product-bchk-beige.md) — Enterprise
- [Cobalt Blue Business Checking](product-bchk-cobalt-blue.md) — Premium
- [Hunter Green Business Checking](product-bchk-hunter-green.md) — Eco
- [Lime Green Business Checking](product-bchk-lime-green.md) — Premium
- [Navy Blue Business Checking](product-bchk-navy-blue.md) — Entry
- [Sky Blue Business Checking](product-bchk-sky-blue.md) — Startup
- [True Blue Business Checking](product-bchk-true-blue.md) — Premium
- [World Blue Business Checking](product-bchk-world-blue.md) — International

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
