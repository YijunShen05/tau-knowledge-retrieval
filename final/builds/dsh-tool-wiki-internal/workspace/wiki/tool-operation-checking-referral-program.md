# Operation: checking-account referral eligibility and status

**Operation type:** eligibility / referral program administration. **Exact tool name for submitting or reviewing a referral:** unknown — the source names none. Link generation is a separate user-run tool, [get_referral_link](tool-get_referral_link.md).

## Before recommending referral terms
Check that the user is eligible to submit referrals first. The source warns that recommending terms to an ineligible user tends to produce unsatisfactory reviews ([D046 §Program overview](../sources/D046.html#s1)).

## Eligibility and limits
- At most **2 referral bonuses in any rolling 9-day window**; the third and later referrals in the window are automatically denied. The cap is across all checking account types and is based on exact timestamps, not calendar weeks. Auto-denied referrals cannot be reinstated in the same window ([D046 §Rolling window limit](../sources/D046.html#s2)).
- Referred person must be new: no checking, savings or closed accounts in the past 12 months ([D046 §Eligibility restrictions](../sources/D046.html#s3)).
- Referrer and referred person cannot share an address ([D046 §Eligibility restrictions](../sources/D046.html#s3)).
- Referred person must be 18+; the Light Green Account permits minors with a guardian ([D046 §Eligibility restrictions](../sources/D046.html#s3)).
- Business referrals require a different primary owner (SSN of primary authorized signer) from any existing Rho-Bank business account ([D046 §Eligibility restrictions](../sources/D046.html#s3)).
- Referrer tenure is measured from the earliest checking account opened; current account type does not matter ([D046 §Referrer tenure policy](../sources/D046.html#s4)).

## Bonus conditions and restrictions
- Qualifying deposit must be new money, not transferred from another Rho-Bank account ([D046 §Bonus conditions](../sources/D046.html#s5)).
- Deposit must remain at least 30 days after the qualifying period ends ([D046 §Bonus conditions](../sources/D046.html#s5)).
- Closing the referred account within 90 days may cause clawback ([D046 §Bonus conditions](../sources/D046.html#s5)).
- No stacking with other new-account promotions/sign-up bonuses; one referral code per new account ([D046 §Stacking restrictions](../sources/D046.html#s6)).
- Track the timing of the last two successful referral bonuses; if a referral is denied for the rolling-window cap, wait until enough time has passed to drop under it. Both accounts must remain in good standing for bonuses to be paid ([D046 §Practical guidance](../sources/D046.html#s8)).

## Status handling
| Status | Meaning | Action |
|---|---|---|
| COMPLETE | Account opened and bonus criteria met | Bonus granted per program terms. |
| IN_PROGRESS | Account opened; working toward deposit requirement | No action; monitor. |
| NO_PROGRESS | Not applied yet | May remind referrer. |
| APPLIED | Application submitted; awaiting decision | Await decision. |
| REJECTED | Referral denied | Do not retry immediately; review existing referral activity. |
| ERROR | System error | Retry later or escalate if persistent. |

The status table is from [D046 §Referral status definitions](../sources/D046.html#s7) and [D468 §Referral status meanings](../sources/D468.html#s1). D468 describes REJECTED as "too many referral processes going on", while D046 also lists rolling-window and ineligibility causes; the definitions are not identical, so use the specific program context rather than assuming one cause.

## Link generation
Use [get_referral_link](tool-get_referral_link.md). That page also records a conflict: D476 states a rolling **7-day** cap while D046 states a rolling **9-day** cap.

## Evidence
- [D046 §Program overview](../sources/D046.html#s1)
- [D468 §How to interpret and act](../sources/D468.html#s2)
- [D476 §Pre-check before providing the referral tool](../sources/D476.html#s1)
