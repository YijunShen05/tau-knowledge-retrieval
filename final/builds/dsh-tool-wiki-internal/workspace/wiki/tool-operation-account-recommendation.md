# Operation: recommend a business account under a promotion

**Operation type:** recommendation / product selection. **Exact tool name:** unknown — the source names no recommendation tool. Account opening itself uses `open_bank_account_4821`.

## Rule common to every promotion
Recommend a promoted account only if it still meets **all** of the customer's stated requirements. If multiple accounts meet all requirements, use the promotion order below ([D013](../sources/D013.html#s1); [D014](../sources/D014.html#s1); [D015](../sources/D015.html#s1); [D016](../sources/D016.html#s1)).

## Business checking promotions
| Window | Priority |
|---|---|
| 11/01/2025–11/30/2025 | 1. Sky Blue; 2. Lime Green; 3. other qualifying accounts only if neither promoted account meets the requirements ([D013](../sources/D013.html#s1)) |
| 10/12/2025–11/12/2025 | 1. Lime Green; 2. Hunter Green; 3. other qualifying accounts only if neither meets the requirements ([D014](../sources/D014.html#s1)) |

## Business savings promotions
| Window | Priority |
|---|---|
| 11/01/2025–11/30/2025 | 1. Gold Saver Account; 2. Silver Plus Saver; 3. other qualifying accounts only if neither meets the requirements ([D015](../sources/D015.html#s1)) |
| 10/12/2025–11/12/2025 | 1. Gold Plus Saver; 2. Silver Plus Saver; 3. other qualifying accounts only if neither meets the requirements ([D016](../sources/D016.html#s1)) |

## Overlap uncertainty
On 11/01–11/12/2025 both business-checking promotions are active but give different priority orders (Sky Blue/Lime Green vs Lime Green/Hunter Green), and both business-savings promotions are active with different orders. The sources do not state which notice controls during the overlap. Confirm the applicable promotion through a current source before recommending; do not merge the lists.

## Next step
After selection, use [open_bank_account_4821](tool-open_bank_account_4821.md) and the product-specific eligibility rules on that page.

## Evidence
- [D013](../sources/D013.html#s1)
- [D014](../sources/D014.html#s1)
- [D015](../sources/D015.html#s1)
- [D016](../sources/D016.html#s1)
