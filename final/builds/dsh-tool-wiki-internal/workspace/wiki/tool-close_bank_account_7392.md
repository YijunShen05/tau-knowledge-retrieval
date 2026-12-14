# tool: close_bank_account_7392

**Category:** [Bank accounts](tool-category-bank-accounts.md) · **Type:** write (closes a bank account) · **Exact interface:** `close_bank_account_7392` — the source gives the tool name only; its exact argument list is **unstated**.

## Common pre-closure requirements
- If an early-closure fee applies, the account balance must be at least the fee amount; otherwise `current_holdings` must be `$0`. The fee is deducted directly from the balance, and there is no alternative payment method.
- Account status is `OPEN`.
- No pending transactions for the account.

Source: [D005 §Pre-Closure Requirements](../sources/D005.html#s1). The same common requirements appear in [D006](../sources/D006.html#s1), [D007](../sources/D007.html#s1) and [D008](../sources/D008.html#s1), with the product-specific additions below.

## Product-specific additions
- **Business checking:** the customer must have no linked business savings accounts still OPEN; close those first ([D007 §Pre-Closure Requirements](../sources/D007.html#s1)).
- **Business savings:** the customer must have at least one active business checking account remaining, because business savings requires a linked business checking account ([D008 §Pre-Closure Requirements](../sources/D008.html#s1)).

## Fees, notice and approvals by product
### Personal checking
| Tier | Accounts | Early closure fee | Notice |
|---|---|---|---|
| Entry | Light Blue, Light Green, Green Fee-Free | $15 if closed within 30 days | 0 days |
| Mid | Blue, Green (checking) | $25 if within 60 days | 3 days |
| Premium | Evergreen | $50 if within 90 days | 7 days |
| Elite | Bluest | $100 if within $180 days | 14 days |

Source: [D005 §Tier-Specific Closure Requirements](../sources/D005.html#s2). No approval is stated.

### Personal savings
| Tier | Accounts | Early closure fee | Notice | Approval |
|---|---|---|---|---|
| Entry | Bronze | $20 if within 60 days | 1 day | — |
| Mid | Silver, Silver Plus | $35 if within 90 days | 5 days | — |
| Premium | Gold, Gold Plus, Gold Years | $75 if within $180 days | 10 days | — |
| Elite | Platinum, Platinum Plus, Diamond Elite | $150 if within $270 days | 21 days | Manager approval required |

Source: [D006 §Tier-Specific Closure Requirements](../sources/D006.html#s2); approval step at [D006 §Closure Procedure](../sources/D006.html#s3).

### Business checking
| Tier | Accounts | Early closure fee | Notice | Approval |
|---|---|---|---|---|
| Entry | Navy Blue | $50 if within 60 days | 7 days | — |
| Mid | True Blue, Sky Blue | $100 if within 90 days | 14 days | — |
| Premium | Cobalt Blue | $200 if within $180 days | 21 days | Supervisor review |
| Elite | Accounts with credit lines over $100,000 | $400 if within $270 days | 30 days | Manager approval |

Source: [D007 §Tier-Specific Closure Requirements](../sources/D007.html#s2); approval step at [D007 §Closure Procedure](../sources/D007.html#s3).

### Business savings
| Tier | Accounts | Early closure fee | Notice | Approval |
|---|---|---|---|---|
| Entry | Bronze Saver | $75 if within 90 days | 10 days | — |
| Mid | Silver Saver | $125 if within $120 days | 14 days | — |
| Premium | Gold Saver | $250 if within $180 days | 21 days | Supervisor review |
| Elite | Platinum Reserve | $500 if within $270 days | 30 days | Manager approval |

Source: [D008 §Tier-Specific Closure Requirements](../sources/D008.html#s2); approval step at [D008 §Closure Procedure](../sources/D008.html#s3).

## Procedure
1. Verify the common and product-specific pre-closure requirements.
2. Determine the account tier and the applicable fee/notice period.
3. Obtain supervisor review or manager approval where the table requires it.
4. Call `close_bank_account_7392`.

Source: [D005 §Closure Procedure](../sources/D005.html#s3); [D006 §Closure Procedure](../sources/D006.html#s3); [D007 §Closure Procedure](../sources/D007.html#s3); [D008 §Closure Procedure](../sources/D008.html#s3).

## Uncertainty
- The source does not state the tool's arguments, return value, or whether the closure is reversible.
- "Within $180 days" and "within $120 days" appear literally in the source; preserve them as written rather than silently correcting them.

## Cross-links
- [get_all_user_accounts_by_user_id_3847](tool-get_all_user_accounts_by_user_id_3847.md) — verify status, balance and linked accounts.
- [transfer_funds_between_bank_accounts_7291](tool-transfer_funds_between_bank_accounts_7291.md) — consolidate balances before closure.

## Evidence
- [D005 §Pre-Closure Requirements](../sources/D005.html#s1)
- [D006 §Tier-Specific Closure Requirements](../sources/D006.html#s2)
- [D007 §Pre-Closure Requirements](../sources/D007.html#s1)
- [D008 §Tier-Specific Closure Requirements](../sources/D008.html#s2)
