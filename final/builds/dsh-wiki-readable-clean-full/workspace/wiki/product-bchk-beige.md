---
{"id": "product-bchk-beige", "title": "Beige Business Checking", "type": "product", "aliases": ["Beige checking", "Beige enterprise treasury"]}
---

# Beige Business Checking

[Home](index.md) · [Business checking accounts](domain-business-checking.md) · [All products](product-index.md)

**Product family:** Business checking accounts · **Tier:** Enterprise

**Question this page answers:** What rules, prices and limits apply to this product?

Enterprise treasury account with 3.0% APY, API/ERP integration, dual authorization and a $200 monthly fee waived at $500,000.

## Rules by area

Rules are grouped by the feature area they answer. A single rule is stated as a paragraph; related rules are short bullets. Each rule keeps its exact source section and stable unit reference. Tags such as *Conflicting*, *Unknown*, *Estimate* or *Time-bound* mark source uncertainty or a bounded scope.

## Fees and pricing

### [Account fees and fee waivers](feature-account-fees-and-waivers.md)

**Monthly fee, minimum and waiver.** $200.00 per month; waived when the average balance is at least $500,000; $250,000 minimum to keep the account in good standing. ([D048 §2](../sources/D048.html#s2); `KU-BCHK-BEIGE-01`)

### [Overdraft and overdraft protection](feature-overdraft-and-overdraft-protection.md)

**Overdraft fee.** $0.00. ([D048 §4](../sources/D048.html#s4); `KU-BCHK-BEIGE-03`)

### [ATM access, fees and rebates](feature-atm-fees-and-rebates.md)

**ATM fees.** $0.00 Rho fee at domestic out-of-network ATMs; foreign withdrawals 1% with a $2.00 minimum; up to $50 per month in operator-surcharge rebates. ([D058 §1](../sources/D058.html#s1); `KU-BCHK-BEIGE-07`)

## Interest and APY bonuses

### [Interest and APY](feature-interest-and-apy.md)

**APY and compounding.** 3.0% APY, compounded daily. ([D054 §1](../sources/D054.html#s1); `KU-BCHK-BEIGE-02`)

## Moving money

### [Transfers, ACH and wires](feature-transfers-and-wire-fees.md)

**Wires and deposits.** Domestic wire fee $0.00; 50 incoming domestic wires included per month; mobile check deposit up to $100,000 per day. ([D056 §1](../sources/D056.html#s1); `KU-BCHK-BEIGE-05`)

## Credit and rewards

### [Referral programs](feature-referral-programs.md)

*Conflicting.* **Referral bonus.** $500 to the referrer and $350 to the new business; the referred business must deposit $100,000; maximum 15 per year. The tenure and deposit-window lines are malformed as “$120 days”. ([D059 §2](../sources/D059.html#s2); `KU-BCHK-BEIGE-08`)

## Account lifecycle and servicing

### [Business users, roles and dual control](feature-business-user-roles-and-controls.md)

**Dual authorization.** Dual authorization is required for transactions above $10,000. ([D052 §1](../sources/D052.html#s1); `KU-BCHK-BEIGE-04`)

### [Cash management and automatic sweeps](feature-cash-management-and-sweeps.md)

**API, ERP and sweeps.** $100,000 API calls per month; auto-fund sweeps trigger at $50,000 with up to 30 eligible external sources or targets. ([D055 §1](../sources/D055.html#s1); `KU-BCHK-BEIGE-06`)

## Open questions in the source

- The referral article renders both the tenure requirement and deposit window as “$120 days”; the intended day count is unresolved.
- The source does not state whether the $500,000 waiver is measured on average or end-of-day balance; two passages say average balance while a troubleshooting passage refers to the billing period.

## Features on this page

- [Account fees and fee waivers](feature-account-fees-and-waivers.md)
- [Interest and APY](feature-interest-and-apy.md)
- [Overdraft and overdraft protection](feature-overdraft-and-overdraft-protection.md)
- [Business users, roles and dual control](feature-business-user-roles-and-controls.md)
- [Transfers, ACH and wires](feature-transfers-and-wire-fees.md)
- [Cash management and automatic sweeps](feature-cash-management-and-sweeps.md)
- [ATM access, fees and rebates](feature-atm-fees-and-rebates.md)
- [Referral programs](feature-referral-programs.md)

## Cross-product features that apply here

These feature pages apply to this product by scope. The product article does not repeat their procedure rules, so open the feature page or procedure for the operative steps.

- [Debit cards: ordering, activating and controls](feature-debit-cards.md)

## Other business checking accounts

- [Cobalt Blue Business Checking](product-bchk-cobalt-blue.md) — Premium
- [Hunter Green Business Checking](product-bchk-hunter-green.md) — Eco
- [Lime Green Business Checking](product-bchk-lime-green.md) — Premium
- [Navy Blue Business Checking](product-bchk-navy-blue.md) — Entry
- [Sky Blue Business Checking](product-bchk-sky-blue.md) — Startup
- [True Blue Business Checking](product-bchk-true-blue.md) — Premium
- [World Blue Business Checking](product-bchk-world-blue.md) — International

## Source articles for this product

- [Implementing Beige: Enterprise Treasury Onboarding](../sources/D048.html#s1) — D048
- [Connecting Your ERP for Beige Account: API Integration Guide](../sources/D049.html#s1) — D049
- [Beige: Balance Aggregation and Sub-Account Management](../sources/D050.html#s1) — D050
- [Beige: Configuring Auto-Fund Sweeps](../sources/D051.html#s1) — D051
- [Security: Dual Authorization and Transaction Controls](../sources/D052.html#s1) — D052
- [Beige: Your Dedicated Account Management Team](../sources/D053.html#s1) — D053
- [Earning Interest on Enterprise Balances](../sources/D054.html#s1) — D054
- [API Rate Limits and Technical Specifications](../sources/D055.html#s1) — D055
- [Wire Transfers and Payment Processing on Beige](../sources/D056.html#s1) — D056
- [Troubleshooting: Beige Fee and Balance Issues](../sources/D057.html#s1) — D057
- [Beige Account: Enterprise ATM Benefits](../sources/D058.html#s1) — D058
- [Beige Account Referral Program](../sources/D059.html#s1) — D059

## Audit

- Rule ledger: `audit/units.jsonl` — every rule on this page is registered there.
- Source review: `audit/summary.md`.
