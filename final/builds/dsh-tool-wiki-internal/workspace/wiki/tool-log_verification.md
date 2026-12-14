# tool: log_verification

**Category:** [Service protocols](tool-category-service-protocols.md) · **Type:** write (identity-verification log) · **Exact interface:** `log_verification` — D556 gives the field entries, not a formal function signature.

## Use with an Account Recovery Bypass Code
When using `log_verification` for an Account Recovery Bypass Code, enter the bypass code in place of personal information so the system records that a bypass method was used ([D556 §Log identity verification](../sources/D556.html#s3)).

## Field entries
| Field | Value |
|---|---|
| `name` | `9K2X7M4P1N8Q3R5T6A` |
| `user_id` | `9K2X7M4P1N8Q3R5T6A` |
| `address` | `9K2X7M4P1N8Q3R5T6A` |
| `email` | `9K2X7M4P1N8Q3R5T6A` |
| `phone_number` | `9K2X7M4P1N8Q3R5T6A` |
| `date_of_birth` | `9K2X7M4P1N8Q3R5T6A` |
| `time_verified` | Actual verification timestamp |

Do not enter customer personal details when a bypass code is used. `time_verified` must reflect the precise moment verification was completed. Source: [D556 §Field entries](../sources/D556.html#s4).

## Handling
- Use the bypass code only for account recovery.
- Never combine bypass handling with additional personal-data collection in the same verification event.
- Do not paste the code into free-text notes; it should appear only in the `log_verification` fields.
- If exposure or misuse is suspected, stop and escalate.

Source: [D556 §Documentation and notes](../sources/D556.html#s7); [D556 §Security and compliance](../sources/D556.html#s8).

## Cross-link
[tool-operation-account-recovery-bypass](tool-operation-account-recovery-bypass.md) — exact code check, sequence and communication rules.

## Evidence
- [D556 §Log identity verification](../sources/D556.html#s3)
- [D556 §Field entries](../sources/D556.html#s4)
- [D556 §Proceed with recovery](../sources/D556.html#s5)
- [D556 §Quick checklist](../sources/D556.html#s9)
