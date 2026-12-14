# tool: request_temporary_debit_card_limit_increase_8374

**Category:** [Debit cards](tool-category-debit-cards.md) · **Type:** write (temporary limit increase) · **Exact interface:** `request_temporary_debit_card_limit_increase_8374(card_id, limit_type, new_limit)`

## Eligibility — all
1. Linked checking account `OPEN` / in good standing.
2. Account at least **60 days** old.
3. No overdraft fees in the last **30 days**.
4. Debit card `ACTIVE`.

Source: [D039](../sources/D039.html#s1).

## Arguments
| Argument | Value |
|---|---|
| `card_id` | Debit card ID. |
| `limit_type` | `'atm'` or `'purchase'`. |
| `new_limit` | The requested temporary limit. |

Source: [D039](../sources/D039.html#s1).

## Limits
- New limit cannot exceed **150%** of the current limit (50% maximum boost).
- Increase lasts **24 hours**, then automatically reverts.
- Only **one** temporary increase per 24-hour period per card.

Source: [D039](../sources/D039.html#s1).

## Caveat
Third-party ATMs may have their own limits that Rho-Bank cannot override ([D039](../sources/D039.html#s1)).

## Evidence
- [D039](../sources/D039.html#s1)
