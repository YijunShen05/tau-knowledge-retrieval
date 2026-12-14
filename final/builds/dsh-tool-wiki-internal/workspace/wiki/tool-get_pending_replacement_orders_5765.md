# tool: get_pending_replacement_orders_5765

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** read-only lookup · **Exact interface:** `get_pending_replacement_orders_5765(credit_card_account_id)`

## Prerequisites
- Correct `credit_card_account_id`.
- Permission to use the tool.
- Ability to authenticate to the internal environment where the tool is available.

Source: [D467 §Prerequisites](../sources/D467.html#s2).

## Procedure
1. Locate the account-level ID (not a card-level ID).
2. Invoke the tool with `credit_card_account_id`.
3. Review for outstanding orders.
4. Document the result in case notes before any closure step.

Source: [D467 §Procedure](../sources/D467.html#s3); [D467 §Example invocation](../sources/D467.html#s4).

## Response
A collection of order records or an empty collection. Typical fields: `order_id`, `status` (`pending`, `shipped`, `delivered`, `cancelled`), `created_at`, `latest_event_at`, optional `notes`.

Source: [D467 §Example response](../sources/D467.html#s5).

## Interpretation
- Empty collection → may proceed with closure checks.
- One or more orders → treat the account as having pending replacement activity unless **every** order is clearly delivered or cancelled.
- Non-final status (`pending`, `shipped`) blocks closure.
- All final (`delivered`, `cancelled`) → proceed with standard closure checks.

Source: [D467 §Interpreting Results](../sources/D467.html#s6).

## Required actions
- Pending: tell the relevant team the account cannot be closed; monitor until delivery or cancellation.
- No pending: note the outcome and continue closure.

Source: [D467 §Required Actions Before Account Closure](../sources/D467.html#s7).

## Troubleshooting
- Invalid ID: use the account-level identifier, confirm format/source.
- Permission denied: ensure role access and re-authenticate.
- Empty/ambiguous: retry; if ambiguous, escalate to support engineering with call context and ID.

Source: [D467 §Troubleshooting](../sources/D467.html#s8).

## Best practice
Run immediately before initiating any closure workflow; record timestamp and outcome; review each order when multiple appear ([D467 §Best Practices](../sources/D467.html#s9)).

## Evidence
- [D467 §Purpose](../sources/D467.html#s1)
- [D467 §Interpreting Results](../sources/D467.html#s6)
