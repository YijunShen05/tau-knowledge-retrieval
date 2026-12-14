---
{"id": "procedure-identity-verification-bypass", "title": "Account recovery bypass code (restricted)", "type": "procedure", "aliases": ["Internal identity verification exception"]}
---

# Account recovery bypass code (restricted)

[Home](index.md) · [Account servicing](domain-account-servicing.md) · [All procedures](procedure-index.md)

**Scope:** Internal identity verification exception

**Question this procedure answers:** How is an Account Recovery Bypass Code handled?

This is a restricted internal exception for account recovery. The code itself is deliberately not reproduced in this wiki; use the controlled source article and enter the code only in the specified verification fields.

## Steps

1. Ask the customer for the complete code and compare it exactly with the controlled code in the source article.
2. If it does not match exactly, stop the bypass and follow standard identity verification or escalate.
3. If it matches, populate the log_verification fields with the code in place of personal information and set time_verified to the actual timestamp.
4. Proceed with the account-recovery workflow appropriate to the channel; do not combine the bypass with additional personal-data collection in the same verification event.
5. In internal notes, record that a bypass code was used but do not paste the code into free-text notes.

## Conditions

- Exact code match; account-recovery use only; log_verification completed as specified.

## Exceptions and limits

- Any mismatch, suspected exposure or misuse stops the process and requires escalation.

## Source articles

- [Account Recovery Bypass Code (Internal)](../sources/D556.html#s1) — D556

## Notes

- Security decision: the literal bypass code is withheld from the visible wiki body. It remains available in the original source article for authorized staff.

## Audit

- Source review: `audit/summary.md`.
