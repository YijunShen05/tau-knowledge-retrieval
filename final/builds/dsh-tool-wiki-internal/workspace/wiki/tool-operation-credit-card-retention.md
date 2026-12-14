# Operation: credit card retention before closure

**Operation type:** retention / closure-prevention workflow. Tools: [get_closure_reason_history_8293](tool-get_closure_reason_history_8293.md), [log_credit_card_closure_reason_4521](tool-log_credit_card_closure_reason_4521.md), [apply_credit_card_account_flag_6147](tool-apply_credit_card_account_flag_6147.md), [downgrade_credit_card_3847](tool-downgrade_credit_card_3847.md).

## Step 1 — verify closure eligibility
Check in order:
1. No active or pending transaction disputes.
2. No pending replacement card (ordered but not received/activated).
3. Account open at least 60 days.
4. Outstanding balance $0.

If any requirement is not met, explain what must be resolved and do **not** proceed with retention offers ([D456 §Step 1](../sources/D456.html#s1)).

## Step 2 — previous retention attempts
Use [get_closure_reason_history_8293](tool-get_closure_reason_history_8293.md) for this account. If a closure reason record exists within the past year, skip retention offers and proceed directly to closure ([D456 §Step 2](../sources/D456.html#s2)).

## Step 3 — log the reason
Ask why the customer wants to close, then log one of the exact reasons with [log_credit_card_closure_reason_4521](tool-log_credit_card_closure_reason_4521.md) ([D456 §Step 3](../sources/D456.html#s3)).

## Step 4 — address the concern
- **Annual fee:** 2+ years as a customer → offer a one-year annual-fee waiver via [apply_credit_card_account_flag_6147](tool-apply_credit_card_account_flag_6147.md). Under 2 years → offer a permanent downgrade to a no-annual-fee card while preserving account history.
- **Not using the card:** remind them of benefits; suggest a recurring subscription.
- **Found a better card:** ask which features; offer a comparable or better Rho-Bank card and help them apply.
- **Unhappy with rewards:** check bonus-category enrollment; suggest ways to maximize rewards.
- **Negative experience:** apologize, gather details, escalate to a supervisor if warranted, consider a modest goodwill credit.

Source: [D456 §Step 4](../sources/D456.html#s4).

## Step 5 — one retention offer
| Card tier | Offer |
|---|---|
| Entry | 500 bonus points or $5 statement credit |
| Mid | 2,000 bonus points or $20 statement credit |
| Premium and above | 5,000 bonus points or $50 statement credit |

Source: [D456 §Step 4](../sources/D456.html#s4).

## Step 6 — accept the decision
If the customer declines, or is ineligible because of prior attempts, thank them and proceed with closure. Do not apply pressure ([D456 §Step 6](../sources/D456.html#s5)). Then use [close_credit_card_account_7834](tool-close_credit_card_account_7834.md).

## Closure reminders
- Unredeemed rewards can be redeemed for 45 days after the closure request; then forfeited.
- A recent annual fee may be fully refundable if closure occurs within 37 days of the charge.

Source: [D456 §Important Reminders](../sources/D456.html#s6).

## Evidence
- [D456 §Step 1](../sources/D456.html#s1)
- [D456 §Step 2](../sources/D456.html#s2)
- [D456 §Step 3](../sources/D456.html#s3)
