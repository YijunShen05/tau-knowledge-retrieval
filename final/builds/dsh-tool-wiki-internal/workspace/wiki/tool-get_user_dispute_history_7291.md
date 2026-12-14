# tool: get_user_dispute_history_7291

**Category:** [Credit card disputes](tool-category-credit-disputes.md) · **Type:** read-only lookup · **Exact interface:** `get_user_dispute_history_7291(user_id)`

## Use
Retrieve all credit card disputes filed by a user, including dates, statuses and transaction details ([D483 §Summary](../sources/D483.html#s1)). Use it for a consolidated dispute list, current status or historical progression, and transaction-level context ([D483 §When to Use](../sources/D483.html#s2)).

## Input
`user_id` (required) — the user's canonical internal identifier ([D483 §Required Input](../sources/D483.html#s3)).

## Procedure
1. Obtain the user_id.
2. Invoke with `user_id`.
3. Review the returned list and transaction details.

Source: [D483 §Procedure](../sources/D483.html#s4).

## Output
Dispute metadata (`dispute_id`, `dispute_date`, `status`, `last_updated_at`), transaction details (`transaction_id`, `transaction_date`, `merchant_name`, `amount`, `currency`, `card_last4`), and optional context (`reason_code`, `outcome`, notes).

Source: [D483 §Expected Output](../sources/D483.html#s5).

## Interpretation
- Verify the list is complete for the queried user.
- Use dates to understand timeline and recency.
- Use status to determine whether action is needed.
- Review transaction details for context.

Source: [D483 §Interpreting Results](../sources/D483.html#s6).

## Errors
- Empty result: no disputes or wrong `user_id`; confirm and retry.
- Permission error: ensure internal privileges.
- Malformed `user_id`: validate and reissue.
- Partial/truncated: retry, then escalate with request context.

Source: [D483 §Error Handling and Troubleshooting](../sources/D483.html#s7).

## Scope
Only credit card disputes for the specified user; handle data under internal privacy requirements ([D483 §Operational Notes](../sources/D483.html#s8)).

## Evidence
- [D483 §Summary](../sources/D483.html#s1)
- [D483 §Procedure](../sources/D483.html#s4)
