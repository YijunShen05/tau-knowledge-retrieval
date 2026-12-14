---
{"id": "feature-business-user-roles-and-controls", "title": "Business users, roles and dual control", "type": "feature", "aliases": []}
---

# Business users, roles and dual control

[Home](index.md) · [All features](feature-index.md)

**Question this page answers:** Who can approve, initiate or view transactions for the business?

Owner limits, Admin/Finance/Auditor powers, approval thresholds and audit retention.

**Ask first:** Which business product, which role is being assigned, and what approval threshold applies?

## How to choose

- Admin, Finance and Auditor are distinct roles: Admin approves to $100,000 and manages users; Finance approves to $50,000; Auditor is read-only for 48 months.
- The joint-holder dual-control threshold is $25,000; the Beige dual-authorization threshold is above $10,000. They are scoped to different products and are not merged.
- A business can assign roles to at most 15 users; role changes take effect after 48 hours and activity logs are kept 5 years.

## Rules by product family

Each row is the same registered rule shown on the product page. The product link is the entry point; the source link opens the supporting section.

### [Business checking accounts](domain-business-checking.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Beige Business Checking](product-bchk-beige.md) | Dual authorization | Dual authorization is required for transactions above $10,000. | Beige Business Checking | Rule | [D052 §1](../sources/D052.html#s1) | `KU-BCHK-BEIGE-04` |
| [World Blue Business Checking](product-bchk-world-blue.md) | Team permissions | Role-based permissions with approval flows; restrict who can add international beneficiaries and require a second approver for first-time payments. | World Blue Business Checking | Rule | [D123 §2](../sources/D123.html#s2) | `KU-BCHK-WORLD-BLUE-07` |

### [Business savings and treasury accounts](domain-business-savings.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Diamond Vault Account](product-bsav-diamond-vault.md) | Authorized users | No stated cap on authorized users; assign roles by responsibility and audit access periodically. | Diamond Vault Account | Conflicting | [D228 §1](../sources/D228.html#s1) | `KU-BSAV-DIAMOND-VAULT-05` |
| [Platinum Reserve Account](product-bsav-platinum-reserve.md) | Authorized users | Maximum 10 authorized users; define initiator, approver and viewer roles. | Platinum Reserve Account | Rule | [D271 §3](../sources/D271.html#s3) | `KU-BSAV-PLATINUM-RESERVE-05` |
| [Silver Plus Saver Account](product-bsav-silver-plus-saver.md) | Authorized users | Up to 4 authorized users. | Silver Plus Saver Account | Rule | [D279 §1](../sources/D279.html#s1) | `KU-BSAV-SILVER-PLUS-SAVER-06` |
| [Silver Saver Account](product-bsav-silver-saver.md) | Authorized users | Up to 3 authorized users. | Silver Saver Account | Rule | [D287 §1](../sources/D287.html#s1) | `KU-BSAV-SILVER-SAVER-06` |

### [Business credit cards](domain-business-credit-cards.md)

| Product | Rule | Detail | Applies to | Basis | Source | Ref |
|---|---|---|---|---|---|---|
| [Business Gold Rewards Card](product-bcard-gold.md) | Employee cards | Up to 37 employee cards. | Business Gold Rewards Card | Rule | [D146 §2](../sources/D146.html#s2) | `KU-BCARD-GOLD-06` |
| [Business Platinum Rewards Card](product-bcard-platinum.md) | Employee cards | Up to 75 employee cards. | Business Platinum Rewards Card | Rule | [D156 §2](../sources/D156.html#s2) | `KU-BCARD-PLATINUM-06` |
| [Silver Zoom Card](product-bcard-silver-zoom.md) | Driver cards and spending caps | Up to 60 driver cards; daily cap per card up to $1,250. | Silver Zoom Card | Rule | [D187 §3](../sources/D187.html#s3) | `KU-BCARD-SILVER-ZOOM-04` |
| [Business Virtual Card Management](product-bcard-virtual.md) | Team groups | Up to 30 team groups, each with a default per-card cap up to $150,000. | Business Virtual Card Management | Rule | [D196 §4](../sources/D196.html#s4) | `KU-BCARD-VIRTUAL-03` |

## Cross-product rules and exceptions

- **Business role authority.** Admin can approve transactions without additional authorization up to $100,000 and manage users and policies; Finance can approve up to $50,000 and handle accounting; Auditor has read-only access to 48 months of activity and cannot initiate, approve or change settings. Applies to: Business account users. ([D255 §1](../sources/D255.html#s1); `KU-POL-059`)
- **Business user cap and setup fee.** A business can assign roles to a maximum of 15 users; the one-time setup fee for advanced roles and permissions is $0.00. Applies to: Business account users. ([D256 §3](../sources/D256.html#s3); `KU-POL-060`)
- **Dual authorization threshold for joint holders.** When dual control is enabled, specified actions need separate authorized users. The joint-holder article triggers this at $25,000; the Beige article triggers dual authorization above $10,000. These are different scopes and are not merged. Applies to: Business accounts with dual control. ([D260 §3](../sources/D260.html#s3); `KU-POL-061`)
- **Role-change and audit retention.** User activity logs are retained for 5 years; a role change takes effect after 48 hours; auditors can view 48 months of history. Applies to: Business account users. ([D262 §1](../sources/D262.html#s1); `KU-POL-062`)

## Unresolved differences

- Dual authorization is above $10,000 on Beige but $25,000 for joint business holders. These are different products/scopes.

## Products with documented rules

- [Beige Business Checking](product-bchk-beige.md) — Enterprise
- [World Blue Business Checking](product-bchk-world-blue.md) — International
- [Diamond Vault Account](product-bsav-diamond-vault.md) — Invitation
- [Platinum Reserve Account](product-bsav-platinum-reserve.md) — Enterprise
- [Silver Plus Saver Account](product-bsav-silver-plus-saver.md) — Mid
- [Silver Saver Account](product-bsav-silver-saver.md) — Entry
- [Business Gold Rewards Card](product-bcard-gold.md) — Premium
- [Business Platinum Rewards Card](product-bcard-platinum.md) — Elite
- [Silver Zoom Card](product-bcard-silver-zoom.md) — Fleet
- [Business Virtual Card Management](product-bcard-virtual.md) — Feature

## Where this feature applies

These links establish scope, not a product-specific rule. The operative rule is above or in the linked procedure.

- [Cobalt Blue Business Checking](product-bchk-cobalt-blue.md) — Premium
- [Hunter Green Business Checking](product-bchk-hunter-green.md) — Eco
- [Lime Green Business Checking](product-bchk-lime-green.md) — Premium
- [Navy Blue Business Checking](product-bchk-navy-blue.md) — Entry
- [Sky Blue Business Checking](product-bchk-sky-blue.md) — Startup
- [True Blue Business Checking](product-bchk-true-blue.md) — Premium
- [Gold Plus Saver Account](product-bsav-gold-plus-saver.md) — Premium
- [Gold Saver Account](product-bsav-gold-saver.md) — Mid

## Audit

- Registered units: `audit/units.jsonl` — this feature's rules are registered there.
- Source review: `audit/summary.md`.
