---
{"id": "product-everyone-pay", "title": "Everyone Pay", "type": "product", "aliases": ["EveryonePay", "P2P payments"]}
---

# Everyone Pay

[Home](index.md) · [Payments and membership](domain-payments-and-membership.md) · [All products](product-index.md)

**Product family:** Payments and membership · **Tier:** Payments

**Question this page answers:** What rules, prices and limits apply to this product?

Rho-Bank person-to-person payment service with tiered sending limits, instant-fee options, 12-hour standard delivery, cancellation windows and blocking.

## Rules by area

Rules are grouped by the feature area they answer. A single rule is stated as a paragraph; related rules are short bullets. Each rule keeps its exact source section and stable unit reference. Tags such as *Conflicting*, *Unknown*, *Estimate* or *Time-bound* mark source uncertainty or a bounded scope.

## Moving money

### [Everyone Pay and person-to-person payments](feature-everyone-pay.md)

- **Sending limits by account status.** New accounts: $750 per day and $7,500 per month. Verified accounts: $3,500 per day and $35,000 per month. Both caps apply at once. ([D587 §1](../sources/D587.html#s1); `KU-EVERYONE-PAY-01`)
- *Conflicting.* **Instant and standard delivery.** Standard transfers settle within 12 hours; instant transfers deliver immediately and carry a $0.75 fee (one article also describes a 0.75% percentage option). ([D558 §1](../sources/D558.html#s1); `KU-EVERYONE-PAY-02`)
- **Cancellation window.** A payment can be canceled within 17 minutes of submission if it has not been claimed or posted. ([D563 §1](../sources/D563.html#s1); `KU-EVERYONE-PAY-03`)
- *Conflicting.* **Contacts and verification.** Contacts must be verified before the first transaction; the contact cap is rendered as “$550 contacts”, which is malformed. ([D557 §2](../sources/D557.html#s2); `KU-EVERYONE-PAY-04`)
- *Conflicting.* **QR transfers.** QR payments are capped at $1,250 per transfer and $3,000 per day; a QR is valid for 17 (unit omitted). ([D572 §2](../sources/D572.html#s2); `KU-EVERYONE-PAY-05`)
- *Conflicting.* **Scheduled payments.** Up to 30 active schedules; minimum 4 days between occurrences (unit omitted); maximum $3,000 per payment; editing locks 13 hours before an occurrence; up to 3 auto-retries. ([D579 §1](../sources/D579.html#s1); `KU-EVERYONE-PAY-06`)
- *Conflicting.* **Split-the-bill.** Up to 30 participants; maximum split total $5,500; payment due 16 (unit omitted); automatic reminders every 4 (unit omitted). ([D594 §1](../sources/D594.html#s1); `KU-EVERYONE-PAY-07`)
- *Conflicting.* **Blocking.** Blocking prevents payment requests and sends, hides the user from suggestions and notifies the blocked user. The maximum blocked-user count is rendered as “$275”, and re-blocking requires a 12-hour wait. ([D602 §1](../sources/D602.html#s1); `KU-EVERYONE-PAY-08`)
- **Limit increases.** Request a higher limit in account settings; review takes up to 4 days; temporary boosts can be up to 30.0% of the current limit. ([D591 §1](../sources/D591.html#s1); `KU-EVERYONE-PAY-09`)

## Product-only features

These feature areas are documented for this product and have no other product membership in the corpus. The rules remain in the sections above; this is the single-product navigation list.

- [Everyone Pay and person-to-person payments](feature-everyone-pay.md) — [D587 §1](../sources/D587.html#s1), [D558 §1](../sources/D558.html#s1), [D563 §1](../sources/D563.html#s1), [D557 §2](../sources/D557.html#s2), [D572 §2](../sources/D572.html#s2), [D579 §1](../sources/D579.html#s1), [D594 §1](../sources/D594.html#s1), [D602 §1](../sources/D602.html#s1), [D591 §1](../sources/D591.html#s1)

## Open questions in the source

- Several values have missing units: QR validity “17”, schedule gap “4”, split due “16”, reminder cadence “4”. They are not converted to days here.
- Instant fee is $0.75 in most articles but one article says “$0.75 dollars or a percentage fee of 0.75%”; the corpus does not resolve which applies.
- The contact cap and max-blocked-user count are malformed with a dollar sign; they are not asserted as numbers.

## Features on this page

- [Everyone Pay and person-to-person payments](feature-everyone-pay.md)

## Other payments and membership

- [Rho Bank Plus](product-rho-bank-plus.md) — Membership

## Source articles for this product

- [Everyone Pay: Getting Started Guide](../sources/D557.html#s1) — D557
- [What is Everyone Pay?](../sources/D558.html#s1) — D558
- [How to send and receive money](../sources/D559.html#s1) — D559
- [Adding and verifying contacts](../sources/D560.html#s1) — D560
- [Sending limits — per day and month](../sources/D561.html#s1) — D561
- [Payment processing times](../sources/D562.html#s1) — D562
- [Canceling a payment](../sources/D563.html#s1) — D563
- [Disputing a payment](../sources/D564.html#s1) — D564
- [Blocking and unblocking users](../sources/D565.html#s1) — D565
- [Common security questions for Everyone Pay](../sources/D566.html#s1) — D566
- [Why can't I send money to this contact?](../sources/D567.html#s1) — D567
- [Why was my Everyone Pay transaction declined?](../sources/D568.html#s1) — D568
- [Why is my payment still pending?](../sources/D569.html#s1) — D569
- [Why can't I cancel my payment?](../sources/D570.html#s1) — D570
- [FAQ: Everyone Pay](../sources/D571.html#s1) — D571
- [QR Transfers: Complete Guide](../sources/D572.html#s1) — D572
- [How QR transfers work](../sources/D573.html#s1) — D573
- [Scanning and sending payments](../sources/D574.html#s1) — D574
- [Troubleshooting: QR not scanning](../sources/D575.html#s1) — D575
- [Why isn't my QR code scanning?](../sources/D576.html#s1) — D576
- [Why did my QR transfer fail?](../sources/D577.html#s1) — D577
- [Security tips for QR transfers](../sources/D578.html#s1) — D578
- [Scheduled Payments: Complete Guide](../sources/D579.html#s1) — D579
- [Setting up recurring payments](../sources/D580.html#s1) — D580
- [Editing or canceling a scheduled payment](../sources/D581.html#s1) — D581
- [Using Everyone Pay for rent or allowance](../sources/D582.html#s1) — D582
- [Troubleshooting: payment didn't go through](../sources/D583.html#s1) — D583
- [Why didn't my scheduled payment go through?](../sources/D584.html#s1) — D584
- [Why can't I edit my scheduled payment?](../sources/D585.html#s1) — D585
- [How do I stop a recurring payment?](../sources/D586.html#s1) — D586
- [Sending Limits: Complete Guide](../sources/D587.html#s1) — D587
- [Sending limits — per day and month](../sources/D588.html#s1) — D588
- [What is Everyone Pay?](../sources/D589.html#s1) — D589
- [Why did I reach my sending limit?](../sources/D590.html#s1) — D590
- [How do I increase my Everyone Pay sending limit?](../sources/D591.html#s1) — D591
- [Why can't I send more than $500 per day?](../sources/D592.html#s1) — D592
- [What's the difference between daily and monthly limits?](../sources/D593.html#s1) — D593
- [Split-the-Bill: Complete Guide](../sources/D594.html#s1) — D594
- [Setting up a group payment](../sources/D595.html#s1) — D595
- [Managing group balances](../sources/D596.html#s1) — D596
- [Splitting restaurant or rent bills](../sources/D597.html#s1) — D597
- [Troubleshooting: uncollected payments](../sources/D598.html#s1) — D598
- [Why hasn't my group member paid yet?](../sources/D599.html#s1) — D599
- [Why can't I create a split payment?](../sources/D600.html#s1) — D600
- [How do I remove someone from a split payment?](../sources/D601.html#s1) — D601
- [User Blocking: Complete Guide](../sources/D602.html#s1) — D602
- [Blocking and unblocking users](../sources/D603.html#s1) — D603
- [Common security questions for Everyone Pay](../sources/D604.html#s1) — D604
- [Why can't I block this user?](../sources/D605.html#s1) — D605
- [How do I unblock someone I previously blocked?](../sources/D606.html#s1) — D606
- [Can blocked users still send me payment requests?](../sources/D607.html#s1) — D607

## Audit

- Rule ledger: `audit/units.jsonl` — every rule on this page is registered there.
- Source review: `audit/summary.md`.
