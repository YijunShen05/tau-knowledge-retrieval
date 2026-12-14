# tool: get_referral_link

**Category:** [Service protocols](tool-category-service-protocols.md) · **Type:** user-run tool (generates a referral link) · **Exact interface:** `get_referral_link(user_id, card_name)`

## Pre-check before providing the tool
- Search the knowledge base to confirm the specific card has a documented referral program.
- Verify the customer's understanding of referral terms. If the customer cites terms that do not match any documented program, clarify the discrepancy.
- If no program is documented, the claimed terms are incorrect, or the referral is likely to be automatically rejected, explain why and **do not provide** the link tool. Do **not** transfer to a human in these cases.

Source: [D476 §Pre-check before providing the referral tool](../sources/D476.html#s1).

## How the customer uses it
Provide the tool and instruct the customer to run it themselves with:
- their own `user_id`,
- the exact `card_name` (e.g., `'Gold Rewards Card'`).

On success, a referral record is created with status `NO_PROGRESS`; the referred person can then use the generated link to apply. Source: [D476 §How the user generates their referral link](../sources/D476.html#s2).

## Authorization
**Agents must not generate the link on the customer's behalf** ([D476 §Important reminders](../sources/D476.html#s3)). This is a user-run tool. Reiterate the correct documented referral terms to prevent confusion and complaints ([D476 §Important reminders](../sources/D476.html#s3)).

## Conflict to preserve
D476 states customers can receive at most 2 referral bonuses in any rolling **7-day** window. D046 states the same cap over a rolling **9-day** window. The sources disagree; do not silently reconcile. The referral terms page is [tool-operation-checking-referral-program](tool-operation-checking-referral-program.md).

## Evidence
- [D476 §Pre-check before providing the referral tool](../sources/D476.html#s1)
- [D476 §How the user generates their referral link](../sources/D476.html#s2)
- [D046 §Rolling window limit](../sources/D046.html#s2)
