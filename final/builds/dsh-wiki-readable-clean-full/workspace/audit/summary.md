# Audit summary

## What was reviewed

- **Source corpus:** 698 original articles, 2,974 section passages, supplied as HTML and mechanically indexed in `host/source_map.tsv` and `host/build/passages.jsonl`.
- **Registered knowledge units:** 473 in `audit/units.jsonl`, each with subject, feature, value, applicability and at least one exact quote tied to a document ID and section anchor.
- **Wiki pages:** 120 — one compact home page, 57 product pages, 32 feature pages, 10 domain pages, 16 procedure pages and four directory index pages (product, feature, procedure, source).
- **Documents cited as evidence:** 448 of 698. The remaining 250 are reachable from the source directory (`wiki/source-index.md`) and, where they belong to a product, from that product’s source list; most are FAQs, tips, troubleshooting variants, duplicate explanations or articles whose body is placeholder-only.

Presentation: product pages state a single rule as a paragraph and related rules as short bullets. The repeated Basis/Ref columns were removed; citations and stable unit IDs sit beside each rule. Tables are reserved for feature comparisons and directory listings. The home page is 47 lines and 623 words, below the 800-word limit, with exhaustive lists on linked child pages.

Every article was parsed and reviewed at title and key-section level; every article that supplied a price, threshold, eligibility rule, exception, deadline or product-specific procedure was opened at passage level and, where it produced a unit, tied to an exact quote. The product families, document counts and evidence coverage are listed below so a reviewer can see exactly where the extraction is dense and where it is intentionally sparse.

The per-document review is in [source-coverage.tsv](source-coverage.tsv); the per-feature sweep is in [feature-coverage.md](feature-coverage.md).

## Source review by family

| Family | Documents | Cited in a unit | Note |
|---|---:|---:|---|
| bank accounts bank accounts (general) | 47 | 37 | Remaining articles are advice, FAQs or duplicate explanations. |
| business checking accounts beige | 12 | 10 | Remaining articles are advice, FAQs or duplicate explanations. |
| business checking accounts cobalt blue | 10 | 9 | Remaining articles are advice, FAQs or duplicate explanations. |
| business checking accounts hunter green | 10 | 10 |  |
| business checking accounts lime green | 8 | 8 |  |
| business checking accounts navy blue | 9 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| business checking accounts sky blue | 10 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| business checking accounts true blue | 11 | 8 | Remaining articles are advice, FAQs or duplicate explanations. |
| business checking accounts world blue | 9 | 9 |  |
| business credit cards business bronze rewards card | 11 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| business credit cards business gold rewards card | 10 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| business credit cards business platinum rewards card | 12 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| business credit cards business silver rewards card | 13 | 8 | Remaining articles are advice, FAQs or duplicate explanations. |
| business credit cards green rewards card | 10 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| business credit cards silver zoom card | 13 | 11 | Remaining articles are advice, FAQs or duplicate explanations. |
| business credit cards virtual card management | 10 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| business savings accounts automatic sweep program | 8 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| business savings accounts bronze saver account | 8 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| business savings accounts diamond vault | 8 | 6 | Remaining articles are advice, FAQs or duplicate explanations. |
| business savings accounts emerald saver | 8 | 6 | Remaining articles are advice, FAQs or duplicate explanations. |
| business savings accounts gold plus saver | 7 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| business savings accounts gold saver account | 9 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| business savings accounts joint business holders + user roles | 9 | 4 | Remaining articles are advice, FAQs or duplicate explanations. |
| business savings accounts platinum reserve account | 10 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| business savings accounts silver plus saver | 7 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| business savings accounts silver saver account | 8 | 6 | Remaining articles are advice, FAQs or duplicate explanations. |
| buy now pay later bnpl bronze | 8 | 4 | Remaining articles are advice, FAQs or duplicate explanations. |
| buy now pay later bnpl diamond | 8 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| buy now pay later bnpl gold | 8 | 2 | Remaining articles are advice, FAQs or duplicate explanations. |
| buy now pay later bnpl management dashboard | 8 | 2 | Remaining articles are advice, FAQs or duplicate explanations. |
| buy now pay later bnpl platinum | 8 | 3 | Remaining articles are advice, FAQs or duplicate explanations. |
| buy now pay later bnpl silver | 8 | 2 | Remaining articles are advice, FAQs or duplicate explanations. |
| checking accounts blue account | 12 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| checking accounts bluest account | 10 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| checking accounts checking accounts (general) | 9 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| checking accounts dark green account | 10 | 6 | Remaining articles are advice, FAQs or duplicate explanations. |
| checking accounts evergreen account | 8 | 6 | Remaining articles are advice, FAQs or duplicate explanations. |
| checking accounts gold years account | 10 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| checking accounts green account (checking) | 12 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| checking accounts green fee-free account | 7 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| checking accounts light blue account | 7 | 6 | Remaining articles are advice, FAQs or duplicate explanations. |
| checking accounts light green account | 13 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| checking accounts purple account | 12 | 8 | Remaining articles are advice, FAQs or duplicate explanations. |
| credit cards bronze rewards card | 8 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| credit cards credit card account logistics | 9 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| credit cards credit card replacements | 5 | 4 | Remaining articles are advice, FAQs or duplicate explanations. |
| credit cards credit cards (general) | 25 | 12 | Remaining articles are advice, FAQs or duplicate explanations. |
| credit cards crypto-cash back | 9 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| credit cards diamond elite card | 9 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| credit cards ecocard | 11 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| credit cards gold rewards card | 5 | 3 | Remaining articles are advice, FAQs or duplicate explanations. |
| credit cards platinum rewards card | 10 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| credit cards silver rewards card | 11 | 10 | Remaining articles are advice, FAQs or duplicate explanations. |
| credit cards virtual card management | 8 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| customer support special support codes | 1 | 0 | No separate unit; reachable from product/home source list. |
| everyone pay everyone pay | 15 | 6 | Remaining articles are advice, FAQs or duplicate explanations. |
| everyone pay qr transfers | 7 | 2 | Remaining articles are advice, FAQs or duplicate explanations. |
| everyone pay scheduled payments | 8 | 1 | Remaining articles are advice, FAQs or duplicate explanations. |
| everyone pay sending limits | 7 | 2 | Remaining articles are advice, FAQs or duplicate explanations. |
| everyone pay split-the-bill | 8 | 2 | Remaining articles are advice, FAQs or duplicate explanations. |
| everyone pay user blocking | 6 | 3 | Remaining articles are advice, FAQs or duplicate explanations. |
| personal subscriptions rho bank plus | 2 | 2 |  |
| savings accounts bronze account | 9 | 6 | Remaining articles are advice, FAQs or duplicate explanations. |
| savings accounts diamond elite account | 11 | 6 | Remaining articles are advice, FAQs or duplicate explanations. |
| savings accounts gold account | 14 | 5 | Remaining articles are advice, FAQs or duplicate explanations. |
| savings accounts gold plus account | 9 | 8 | Remaining articles are advice, FAQs or duplicate explanations. |
| savings accounts green account (savings) | 9 | 6 | Remaining articles are advice, FAQs or duplicate explanations. |
| savings accounts platinum account | 10 | 7 | Remaining articles are advice, FAQs or duplicate explanations. |
| savings accounts platinum plus account | 9 | 8 | Remaining articles are advice, FAQs or duplicate explanations. |
| savings accounts silver account | 9 | 6 | Remaining articles are advice, FAQs or duplicate explanations. |
| savings accounts silver plus account | 9 | 8 | Remaining articles are advice, FAQs or duplicate explanations. |

## Product and feature coverage

- **Product families/pages:** 57. Product pages exist for every documented account and card product, plus Everyone Pay, Rho Bank Plus, the two virtual-card programs and the five BNPL tiers.
- **Features:** 32 concrete feature pages, derived from recurring questions in the corpus (fees, overdraft, ATM, APY, bonuses, transfers, deposits, statements, cards, disputes, rewards, protections, referrals, virtual cards, BNPL, payments, roles, sweeps, security, redemption, sustainability, concierge, membership, checks, FDIC).
- **Domains:** 10. Every product belongs to one domain; every feature with a supported product membership appears in that domain’s feature map.
- **Rule reuse:** every product page and its feature page cite the same unit IDs. 384 product-scoped units are reused on a feature page; 89 cross-product units sit on feature, domain or procedure pages.

| Feature | Units | Products with a documented membership |
|---|---:|---:|
| Account fees and fee waivers | 38 | 35 |
| Overdraft and overdraft protection | 13 | 13 |
| ATM access, fees and rebates | 23 | 21 |
| Interest and APY | 34 | 34 |
| APY bonuses and stacking | 31 | 26 |
| Mobile check deposit | 30 | 29 |
| Transfers, ACH and wires | 31 | 28 |
| Statements and paperless requirements | 4 | 4 |
| Account opening and eligibility | 26 | 18 |
| Account closing | 15 | 8 |
| Direct deposit | 3 | 1 |
| Debit cards: ordering, activating and controls | 12 | 2 |
| Debit card disputes and Regulation E | 8 | 0 |
| Card rewards and categories | 27 | 14 |
| Credit card rates, fees and limits | 21 | 13 |
| Card protections, travel cover and lounges | 8 | 8 |
| Credit card replacements | 4 | 0 |
| Credit card disputes and provisional credit | 6 | 0 |
| Credit limit increases | 2 | 0 |
| Referral programs | 33 | 27 |
| Virtual cards | 13 | 4 |
| Buy now, pay later | 19 | 5 |
| Everyone Pay and person-to-person payments | 9 | 1 |
| Business users, roles and dual control | 14 | 10 |
| Cash management and automatic sweeps | 11 | 6 |
| Security alerts, velocity blocks and PIN locks | 7 | 0 |
| Rewards redemption | 2 | 1 |
| Sustainability and carbon offsets | 8 | 8 |
| Concierge and lounge access | 9 | 8 |
| Rho Bank Plus membership | 4 | 1 |
| Checks, cashier’s checks and stop payments | 6 | 6 |
| FDIC insurance and account protection | 2 | 2 |

## Cross-product sweeps performed

After accepting each shared feature, the corpus was searched again for alternate terms and related actions. The following terms were used across all 698 articles: fee, waiver, minimum balance, overdraft, ATM, foreign, rebate, APY, interest, compound, bonus, linked, relationship, mobile deposit, transfer, ACH, wire, paper statement, e-statement, referral, annual fee, APR, credit limit, purchase protection, travel insurance, lounge, dispute, provisional credit, virtual card, authorized user, role, sweep, BNPL, installment, late fee, QR, split, block, carbon, tree, FDIC.

Where a feature appeared outside the article that first suggested it, the supporting unit was added to the same feature page. Examples: the credit-card APY stacking rule was found in the general policy articles (D044/D045), not only on savings pages; the $200 ATM affidavit rule was found in the ATM-dispute article (D033), not only in the general dispute article; business dual-authorization appears both in the Beige security article (D052) and the joint-holder article (D260), with different thresholds that are kept separate.

## Unresolved conflicts and documented gaps

These are preserved rather than reconciled by invention. Each is also flagged on the relevant product or feature page.

- **Account fees and fee waivers:** Some business checking products publish both a minimum balance and a higher fee-waiver balance; these are different tests and are shown separately.
- **Overdraft and overdraft protection:** An overdraft fee of $0.00 does not mean overdraft coverage exists. Green checking declines the transaction; Blue charges $0 for the overdraft but $12.50 per protection transfer.
- **ATM access, fees and rebates:** Rebate caps are monthly and product-specific; they do not change the underlying fee. ATM operator surcharges are separate and may not be rebated.
- **Interest and APY:** Gold savings states 5.5% + 0.025% = 6.0% (arithmetic gives 5.525%). Green savings states 4.0% + 0.5% = 4.75% (arithmetic gives 4.5%). Both are flagged as unresolved.
- **APY bonuses and stacking:** Credit-card bonus tables repeat different percentages for the same card across savings products. Use the table on the savings product page, not a cross-product average.
- **APY bonuses and stacking:** Bronze savings has two different card-bonus lists that do not reconcile.
- **APY bonuses and stacking:** Silver savings says a Platinum Rewards Card adds “+0.2%” and later describes a 0.025% relationship bonus; the corpus does not reconcile them.
- **Mobile check deposit:** Limits range from $500 (Light Green) to $100,000 (Beige, Diamond Vault). The limit is per account, not per customer.
- **Transfers, ACH and wires:** Several articles render fees as “Yes” instead of an amount, and some transfer-limit lines omit the currency unit. Those values are not normalized here.
- **Statements and paperless requirements:** Green savings, Hunter Green and Emerald Saver require paperless statements; other accounts offer paper at a fee or free.
- **Account opening and eligibility:** Personal checking: age 18+ and at most 4 accounts. Personal savings: 14 days of checking tenure and fewer than 5 savings accounts. Business checking: a $500 personal checking balance and at most 6 accounts. Business savings: a 30-day, $2,500 business checking relationship and fewer than 4 savings accounts.
- **Account closing:** The personal checking and savings tier schedules list different fee amounts and windows. A product not listed in its schedule (Dark Green, Purple) has no documented early-closure fee.
- **Debit cards: ordering, activating and controls:** Debit replacement limits use a rolling 12-month window; credit card replacement limits use a 60-day window. The two are not interchangeable.
- **Card rewards and categories:** Platinum Rewards Card is titled “Earning 4% Cash Back” but its earning article and two other articles say 10%. The conflict is unresolved; the card page shows both.
- **Card rewards and categories:** Business Platinum pays 4% on travel/software/media and 1.5% elsewhere; Business Silver pays 10% on travel/software and 1% elsewhere. Higher headline rate does not mean higher tier.
- **Credit card rates, fees and limits:** Several credit-score fields are rendered with a dollar sign (for example “$640”). They are credit scores, not dollar amounts.
- **Credit card replacements:** Expedited credit-card replacement is free at Premium and above; debit-card replacement has its own separate shipping table with a $35 rush option.
- **Credit card disputes and provisional credit:** Debit provisional credit is required under Regulation E when the conditions are met; credit card provisional credit is discretionary and tier-capped. Do not merge the two.
- **Credit limit increases:** Entry-tier account age and cooldown are rendered as “$120” days in one article; read as 120 days while noting the malformed source.
- **Referral programs:** Checking referrals use a 9-day rolling window; credit card referrals use a 7-day window. Several product articles state annual caps that are separate from the rolling cap.
- **Virtual cards:** Business virtual cards: 275 active cards, limits to $150,000, 30 groups. Personal virtual cards: 60 active cards, $25 annual fee, limits to $30,000.
- **Buy now, pay later:** Bronze, Gold, Platinum and Silver bodies are placeholders; titles mention terms the body does not state. Diamond’s numeric thresholds are malformed (“$502500.00”, “$50125000.00”, “$2505000.00”).
- **Everyone Pay and person-to-person payments:** Instant transfer fee is $0.75 in most articles but one says “$0.75 dollars or a percentage fee of 0.75%”. Contact cap, blocked-user cap and several time values are malformed or missing units.
- **Business users, roles and dual control:** Dual authorization is above $10,000 on Beige but $25,000 for joint business holders. These are different products/scopes.
- **Cash management and automatic sweeps:** The checking-to-savings sweep and the investment sweep are different programs. Gold Plus uses a $50,000 investment threshold; Gold Saver uses a $1,000 checking target and $100 minimum sweep.
- **Security alerts, velocity blocks and PIN locks:** A velocity block, a customer-initiated fraud alert, a bank-initiated fraud alert and a PIN lock are four different states with different clearance paths.
- **Rewards redemption:** Redemption minimums differ by card, not just by redemption method: Bronze $17, Silver $17, Gold $15, Platinum $15, Diamond Elite $5, EcoCard 3,000 points, Crypto $30.
- **Sustainability and carbon offsets:** Evergreen’s tree threshold is $750 in the overview and $1,000 in the impact article. Hunter Green and Green Rewards use different carbon units (pounds vs grams) and rates.
- **Concierge and lounge access:** Lounge allowances are per account year and are not comparable across products: Purple 6, Business Gold 9, Business Platinum unlimited.
- **Rho Bank Plus membership:** The margin interest formulas are labeled estimates; actual charges follow the monthly statement.
- **Checks, cashier’s checks and stop payments:** Cashier’s-check fees range from $0 (Bluest) to $10 (Light Blue, Purple), and stop-payment fees from $0 (Bluest) to $30 (Blue, Light Blue).
- **FDIC insurance and account protection:** The source states that extended coverage uses partner banks but does not state a coverage amount.

### Placeholder-only products

- **BNPL Bronze, Gold, Platinum and Silver:** the bodies are dominated by `[value not available]`. Titles mention a $500 Bronze limit, 4 installments over 6 weeks, a 0% Gold intro APR and 6-month Platinum financing, but the body fields do not confirm them. The wiki records the title/body conflict and asserts no term.
- **BNPL Management Dashboard:** the dashboard totals, overdue count, date filters and early-payment reward fields are placeholders. The page documents the workflow but no threshold or amount.
- **Several business-savings and business-checking values** are rendered as “Yes”, “No” or `-1` where a number was expected. They are quoted literally and not converted into dollar amounts or caps.

### Arithmetic and definition conflicts

- Gold Savings: 5.5% + 0.025% is stated as 6.0%; arithmetic gives 5.525%.
- Green Savings: 4.0% + 0.5% is stated as 4.75%; arithmetic gives 4.5%.
- Evergreen checking: one tree per $750 in the overview versus one tree per $1,000 in the impact article.
- Platinum Rewards Card: the earning article and two later articles say 10% cash back; the article title says 4%.
- Light Green: daily card-purchase limit is $300 in the overview and $250 in the specifications table.
- Light Green: the article title asks about the holder turning 25, while the body says the automatic move to an adult account happens at 24.
- Silver Savings: Platinum Rewards Card is said to add “+0.2%” in one place and a 0.025% relationship bonus in another.
- Bronze Savings: two card-bonus tables list different cards and rates.
- BNPL Diamond: “$502500.00”, “$50125000.00” and “$2505000.00” appear to be concatenated values; the intended thresholds are unresolved.
- Everyone Pay: the instant fee is $0.75 in most articles but one says “$0.75 dollars or a percentage fee of 0.75%”; the contact cap and blocked-user cap are malformed with a dollar sign; QR validity, schedule gap, split due date and reminder cadence omit their units.
- Several credit scores are rendered with a dollar sign (“$640”, “$750”, “$120 days”). They are treated as scores/days, not dollar amounts, and the malformed source is noted.
- “$120 days” and “$140 supported regions” are malformed concatenations; they are not used as dollar amounts or counts.

## Editorial and security decisions

- **Bypass code withheld:** article D556 contains a literal Account Recovery Bypass Code. The procedure page documents when the code may be used, the exact-match rule and the logging fields, but deliberately does not reproduce the code in visible prose. Authorized staff must take it from the controlled source article.
- **Time-bound notices kept separate:** the business-product recommendation priorities (D013–D016), the 11/13 payment-reflection incident (D478) and the 11/14 credit-bureau incident (D479) are labeled with their active windows and are not presented as permanent policy. The direct-deposit escalation threshold (eight requests) is likewise treated as a scripted protocol, not a general service standard.
- **Advice vs rule:** tips and “practical guidance” passages are paraphrased as advice; prices, thresholds and eligibility tests are stated as rules and carry the exact source quote. Examples are labeled as examples; the Rho Bank Plus interest formulas are labeled estimates.
- **No outside knowledge:** no product, rate or fee was supplied from outside the corpus. Where a field is unstated, the page says so.

## Verification performed

- `wiki/index.md` is a compact visible starting directory (47 lines, 623 words) linking the four directory pages and the ten domain pages; all exhaustive lists live on `product-index.md`, `feature-index.md`, `procedure-index.md` and `source-index.md`.
- Every internal Markdown link and every `../sources/Dxxx.html#sN` or original-JSON link was resolved by a script; the audit ledger is exposed through one allowed plain link on the home page; other audit artifacts are referenced as code paths outside the wiki page graph. The generated link list is in `audit/links.txt` and the machine-readable result in `audit/verification.json`.
- Every one of the 473 units was checked so that its quoted evidence is a verbatim span of the cited original article, matches the generated section passage exactly, and has the catalog document ID. All 1226 evidence quotes were checked against both the original JSON and the generated source page.
- Every product page was checked to contain all of its own unit IDs; every feature page was checked to contain all units for that feature; every extra unit was checked to appear on at least one page.
- Every page was checked for JSON-valid YAML front matter with `id`, `title`, `type` and `aliases`.
- Every product page links its domain and feature pages; every feature page links the products with documented rules and the products in scope; domain pages link their products, procedures and cross-cutting features.
- Final verification run: 0 errors. The machine-readable result is `audit/verification.json`; the checked link inventory is `audit/links.txt`.

## Known limitations

- 250 articles are not cited by a unit. They are still reachable, but a reviewer who needs a rule that exists only in one of those articles should open it directly from the source directory. Most are FAQs, tips, troubleshooting pages, duplicate narratives or placeholder-only BNPL dashboard articles.
- Some product articles contradict each other within the same family (for example, monthly-fee waiver thresholds or card APY tables). The wiki keeps each product’s own article as the scope and does not average across products.
- Where the source’s own sentence is malformed, the wiki quotes the literal value and labels the intended meaning as unresolved. It does not silently repair it.
