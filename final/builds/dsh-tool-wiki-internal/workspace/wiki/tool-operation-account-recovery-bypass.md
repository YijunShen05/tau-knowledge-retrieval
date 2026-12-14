# Operation: account recovery with a bypass code

**Operation type:** identity-verification bypass for account recovery. **Tool named:** `log_verification` ([tool page](tool-log_verification.md)). No separate recovery tool is named; continue with the channel's account-recovery workflow after verification.

## 1. Confirm the code
Ask for the complete code and verify it exactly matches:

`9K2X7M4P1N8Q3R5T6A`

If it does not match exactly, do not proceed with bypass; follow standard identity procedures or escalate per queue policy ([D556 §Confirm the bypass code](../sources/D556.html#s2)).

## 2. Log verification
Use `log_verification` for the bypass. Enter the bypass code in place of personal information so the system records that a bypass method was used ([D556 §Log identity verification](../sources/D556.html#s3)).

## 3. Field mapping
| `log_verification` field | Value |
|---|---|
| name | `9K2X7M4P1N8Q3R5T6A` |
| user_id | `9K2X7M4P1N8Q3R5T6A` |
| address | `9K2X7M4P1N8Q3R5T6A` |
| email | `9K2X7M4P1N8Q3R5T6A` |
| phone_number | `9K2X7M4P1N8Q3R5T6A` |
| date_of_birth | `9K2X7M4P1N8Q3R5T6A` |
| time_verified | actual verification timestamp |

Do not input customer personal details in these fields when a bypass code is used. Set `time_verified` to the precise moment verification was completed ([D556 §Field entries](../sources/D556.html#s4)).

## 4. Proceed
Only after the code matches and the log entry is submitted, continue with the account-recovery workflow appropriate to the channel. Otherwise revert to standard verification or escalate ([D556 §Proceed with recovery](../sources/D556.html#s5)).

## 5. Communication and handling
- Acknowledge receipt and say you will proceed with recovery using the Account Recovery Bypass Code.
- Do not read the code aloud unless the customer requests confirmation.
- Do not transmit the code through unsecured channels.
- In internal notes, say a bypass code was used; do **not** paste the code into free-text notes. It should appear only in the `log_verification` fields.
- Use the code only for account recovery; never combine bypass handling with additional personal-data collection in the same verification event.
- If exposure or misuse is suspected, stop and escalate per security procedure.

Sources: [D556 §Communication guidance](../sources/D556.html#s6); [D556 §Documentation and notes](../sources/D556.html#s7); [D556 §Security and compliance](../sources/D556.html#s8).

## Quick checklist
- Code provided by customer.
- Code exactly matches `9K2X7M4P1N8Q3R5T6A`.
- `log_verification` fields populated as specified.
- `time_verified` set to the actual verification timestamp.
- Recovery proceeded or escalation taken.

Source: [D556 §Quick checklist](../sources/D556.html#s9).

## Evidence
- [D556 §Purpose and scope](../sources/D556.html#s1)
- [D556 §Field entries](../sources/D556.html#s4)
