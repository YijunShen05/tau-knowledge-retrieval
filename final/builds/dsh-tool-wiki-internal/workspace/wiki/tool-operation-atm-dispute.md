# Operation: ATM dispute special procedures

**Operation type:** dispute intake / evidence gathering. **Tools named:** `get_atm_deposit_images_8473` for images ([D033](../sources/D033.html#s1)); the formal dispute uses [file_debit_card_transaction_dispute_6281](tool-file_debit_card_transaction_dispute_6281.md). No separate ATM dispute tool is named.

## First classify the ATM
For any ATM dispute, determine whether the ATM is Rho-Bank branded or third-party. D031 requires this classification before filing ([D031](../sources/D031.html#s1)).

## Rho-Bank ATM
### Cash discrepancy (wrong amount or no cash)
- View recent transactions on the corresponding checking accounts to pull ATM journal records.
- Compare the journal record with the customer's claim.
- If confirmed, provisional credit is issued immediately with no waiting period.
- If the journal shows the correct amount was dispensed, tell the customer the claim cannot be validated but they may still file a formal dispute.

### Deposit not credited
- Use [get_atm_deposit_images_8473](tool-get_atm_deposit_images_8473.md) to retrieve envelope/check images.
- Compare with the expected deposit amount.
- Deposit disputes may take up to 45 days because of physical verification.

### Card retained by ATM
- Rho-Bank ATM: card can be retrieved from a branch within 3 business days.
- Offer retrieval **or** close the old card and order a replacement.
- No dispute is needed unless there are also unauthorized transactions.

Source: [D033](../sources/D033.html#s1).

## Third-party ATM
- Submit a chargeback request to the ATM owner/network.
- Investigation extends to 90 days.
- Provisional credit is still required within 10 business days.
- Customer may need to sign an affidavit if the disputed amount exceeds $200.

Source: [D033](../sources/D033.html#s1).

## Affidavit (cash discrepancy over $200)
- An Electronic Fund Transfer Error Resolution Affidavit is emailed to the registered email address.
- Customer has 10 business days to sign and return it.
- Failure to return may result in denial.
- Signing a false affidavit is a federal offense.

Source: [D033](../sources/D033.html#s1).

## Evidence
- [D033](../sources/D033.html#s1)
- [D031](../sources/D031.html#s1)
