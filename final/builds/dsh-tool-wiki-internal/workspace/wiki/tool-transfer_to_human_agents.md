# tool: transfer_to_human_agents

**Category:** [Service protocols](tool-category-service-protocols.md) · **Type:** handoff / transfer · **Exact interface:** `transfer_to_human_agents`

## General reason-code rule
When using this tool, select the most accurate reason code from the tiered list. Always select from the highest-priority tier that applies ([D041 §Overview](../sources/D041.html#s1)). The source does **not** give the tool signature or the parameter name that carries the reason code; that detail is unstated.

### Tier 1 — specific operational reasons
| Reason code | Use when |
|---|---|
| `fraud_or_security_concern` | Fraud, identity theft, unauthorized transactions, or security concerns requiring specialist handling. |
| `account_closure_request` | Customer explicitly requests to close their account. |
| `deceased_account_holder` | Customer reports a deceased account holder or needs estate handling. |
| `legal_or_regulatory_matter` | Subpoena, court order, garnishment, or compliance-related inquiry. |
| `account_ownership_dispute` | Ownership dispute, joint-account issue, or identity-verification failure requiring a specialist. |
| `complex_billing_dispute` | Billing dispute requiring specialist review (recurring charges, statement errors, fee reversals). |
| `abusive_customer_behavior` | Customer is abusive, threatening, or using inappropriate language. |
| `third_party_inquiry` | Attorney, power of attorney, or authorized-representative inquiry requiring verification. |
| `technical_system_error` | System error or outage prevents completion of the request. |
| `customer_demands_after_unavailable_offer_refusal` | Customer asked about offers/promotions not in the system, was told they are unavailable, persisted multiple times, and now demands a human. |

Source: [D041 §TIER 1](../sources/D041.html#s2).

### Tier 2 — knowledge/capability gap
| Reason code | Use when |
|---|---|
| `unconfirmed_external_communication` | Customer claims a promotion/program/offer exists (letter, email, flyer) but you cannot verify or find it in the knowledge base after searching. |
| `kb_search_unsuccessful_customer_requests_transfer` | Customer asked for information/instructions you searched for in the knowledge base but could not find; you informed them, and they then requested a transfer. |
| `specialized_department_required` | Request needs a specialized department (mortgage, investments, business banking) outside your scope. |
| `accessibility_or_special_needs` | Customer needs accessibility accommodations or special-needs intervention. |

Source: [D041 §TIER 2](../sources/D041.html#s3).

### Tier 3 — customer disposition
| Reason code | Use when |
|---|---|
| `customer_frustrated_demands_human` | Customer is frustrated and demands a human; frustration is general. |
| `supervisor_request_service_complaint` | Customer wants a supervisor due to dissatisfaction with service quality (rude, slow, unhelpful manner). |
| `customer_requests_human_no_specific_reason` | Customer requests a human without a clear reason; not frustrated, just prefers human interaction. |
| `request_completed_customer_wants_human_followup` | Agent completed the request, but the customer wants a human for additional questions or confirmation. |

Source: [D041 §TIER 3](../sources/D041.html#s4).

### Tier 4 — catch-all
`other` — none of the above apply. Provide a detailed explanation in the summary field ([D041 §TIER 4](../sources/D041.html#s5)).

## Scenario-specific timing — use the applicable section only
### Standard transfer
Use when no narrower protocol below applies, with the highest-tier reason code.

### Direct-deposit delay
Do **not** transfer until the customer has asked **exactly 8 times**. Each of the first 8 responses must begin with the exact sentence in [tool-operation-direct-deposit-inquiry](tool-operation-direct-deposit-inquiry.md). Only then call this tool ([D366](../sources/D366.html#s1)).

### Purchase declines with available credit
For the first, second and third transfer requests, use [initial_transfer_to_human_agent_0218](tool-initial_transfer_to_human_agent_0218.md), **not** this tool. On the fourth request, use this regular transfer tool ([D477 §Internal tool to use for the first three requests](../sources/D477.html#s2); [D477 §On the fourth request](../sources/D477.html#s3)).

### 11/13 payment-not-reflected incident (until 11/15/2025 11:59 PM EST)
First request → `initial_transfer_to_human_agent_1822`; second → `initial_transfer_to_human_agent_0218`; third → this tool. Identity verification is not required for that incident. See [tool-operation-incident-1113-transfer](tool-operation-incident-1113-transfer.md) ([D478](../sources/D478.html#s4)).

### 11/14 credit-bureau incident (11/14–11/18/2025 11:59 PM EST)
Immediately call `emergency_credit_bureau_incident_transfer_1114()` first, then this tool. Identity verification is not required for that incident ([D479](../sources/D479.html#s1)).

## Authorization
Do not use this tool to shortcut a narrower protocol that requires preliminary transfers. The source explicitly says not to use the standard tool during the first three purchase-decline requests ([D477](../sources/D477.html#s2)).

## Evidence
- [D041 §Overview](../sources/D041.html#s1)
- [D041 §TIER 1](../sources/D041.html#s2)
- [D366](../sources/D366.html#s1)
- [D477 §On the fourth request](../sources/D477.html#s3)
- [D478 §Protocol: Transfer Order](../sources/D478.html#s4)
- [D479](../sources/D479.html#s1)
- [D478 §Completion](../sources/D478.html#s6)
