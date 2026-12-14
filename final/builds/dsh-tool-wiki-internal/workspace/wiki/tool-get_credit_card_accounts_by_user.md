# tool: get_credit_card_accounts_by_user

**Category:** [Credit cards](tool-category-credit-cards.md) · **Type:** read-only lookup · **Exact interface:** `get_credit_card_accounts_by_user` — the source names the tool but does not give a formal parameter list.

## Use
- Cross-product security check after a lost/stolen debit card: retrieve any credit card accounts for the customer, including all active and closed accounts ([D030 §How to Check for Credit Cards](../sources/D030.html#s3)).
- Find a card account ID before applying a statement credit ([D484 §Tool Arguments](../sources/D484.html#s3)).

## Output
D030 says it returns all active and closed credit card accounts. D484 confirms it can be used to find the `credit_card_account_id`. The full return schema is not stated.

## Cross-links
- [tool-operation-lost-stolen-cross-product](tool-operation-lost-stolen-cross-product.md)
- [apply_statement_credit_8472](tool-apply_statement_credit_8472.md)
- [order_replacement_credit_card_7291](tool-order_replacement_credit_card_7291.md)

## Evidence
- [D030 §How to Check for Credit Cards](../sources/D030.html#s3)
- [D484 §Tool Arguments](../sources/D484.html#s3)
