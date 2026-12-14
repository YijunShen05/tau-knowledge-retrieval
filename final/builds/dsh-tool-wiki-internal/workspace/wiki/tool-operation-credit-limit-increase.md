# Operation: credit limit increase (CLI) workflow

**Operation type:** ordered approval workflow. **Tools:** [submit_credit_limit_increase_request_7392](tool-submit_credit_limit_increase_request_7392.md), [get_credit_limit_increase_history_4829](tool-get_credit_limit_increase_history_4829.md), [get_payment_history_6183](tool-get_payment_history_6183.md), [approve_credit_limit_increase_5847](tool-approve_credit_limit_increase_5847.md), [deny_credit_limit_increase_5848](tool-deny_credit_limit_increase_5848.md).

**Order matters:** D460 says these steps must be followed in the exact order listed ([D460 §Purpose](../sources/D460.html#s1)).

## Step 0 — confirm the amount is within limits
Before submitting, compare the requested increase with the tier maximum:
- Entry: 25% of current credit limit per request.
- Mid: 50%.
- Premium: 50%.

If over the maximum, tell the customer the maximum and ask them to adjust; do **not** submit an over-limit request ([D459 §Maximum Credit Limit Increase Amounts](../sources/D459.html#s4); [D460 §Step 0](../sources/D460.html#s2)).

## Step 1 — submit the request
Call [submit_credit_limit_increase_request_7392](tool-submit_credit_limit_increase_request_7392.md) with `credit_card_account_id`, `user_id` and integer `requested_increase_amount` (e.g., 1000 for a $1,000 increase). This creates the formal record before eligibility checks, which are internal and not exposed to customers ([D460 §Step 1](../sources/D460.html#s3); [Tool Arguments](../sources/D460.html#s4)).

## Step 2 — verify all basic eligibility
You must check **all** of these before approving or denying:
1. Account age meets the tier minimum. *(D460 requires this but does not state the minimum days.)*
2. Cooldown period — use [get_credit_limit_increase_history_4829](tool-get_credit_limit_increase_history_4829.md); if a request exists within the cooldown, deny and give the next eligible date.
3. No active disputes.
4. No outstanding replacement card orders.
5. Account current, no past-due balance.
6. Utilization below the tier maximum threshold. *(D460 requires this but does not state the threshold.)*

Source: [D460 §Step 2](../sources/D460.html#s5).

## Step 3 — payment history and requested amount
D460's Step 3 section is effectively empty (it contains only "."). The separate CLI criteria article supplies the payment-history requirement:
- Entry: 6 consecutive on-time months.
- Mid: 3 consecutive on-time months.
- Premium: 3 consecutive on-time months.

Use [get_payment_history_6183](tool-get_payment_history_6183.md) with the appropriate `months` value ([D459 §Payment History Requirements](../sources/D459.html#s2); [D460 §Step 3](../sources/D460.html#s7)).

## Step 4 — process the decision
- All requirements met and amount within limits: [approve_credit_limit_increase_5847](tool-approve_credit_limit_increase_5847.md) with the new total credit limit.
- Any requirement not met: [deny_credit_limit_increase_5848](tool-deny_credit_limit_increase_5848.md) with the exact denial reason.

Source: [D460 §Step 4](../sources/D460.html#s8).

## Step 5 — communicate
Tell the customer the decision. For approval, confirm the new limit. For denial, explain the reason and when they may reapply ([D460 §Step 5](../sources/D460.html#s11)).

## Evidence
- [D459 §Payment History Requirements](../sources/D459.html#s2)
- [D460 §Purpose](../sources/D460.html#s1)
- [D460 §Step 2](../sources/D460.html#s5)
