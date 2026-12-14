# tool: get_atm_deposit_images_8473

**Category:** [Debit card disputes](tool-category-debit-disputes.md) · **Type:** read-only image lookup · **Exact interface:** `get_atm_deposit_images_8473` — D033 gives the name only; exact arguments and return fields are **unstated**.

## Use
In a Rho-Bank ATM "deposit not credited" dispute, retrieve envelope/check images and compare them with the expected deposit amount. Deposit disputes may take up to 45 days because of physical verification ([D033](../sources/D033.html#s1)).

## Workflow context
1. Confirm the ATM is Rho-Bank branded.
2. Call the image tool.
3. Compare the image with the expected deposit.
4. File a formal dispute if appropriate using [file_debit_card_transaction_dispute_6281](tool-file_debit_card_transaction_dispute_6281.md) with `dispute_category = 'atm_deposit_not_credited'`.

See [tool-operation-atm-dispute](tool-operation-atm-dispute.md) for the full ATM branching.

## Authorization
Read-only. Do not use this as evidence for a third-party ATM, where a chargeback request to the ATM owner/network is required.

## Evidence
- [D033](../sources/D033.html#s1)
