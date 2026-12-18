# Commercial launch checklist

Status: not approved for sale.

## Product definition
Lite is a local recall-map path selector. Do not market it as an AI answer engine, embedding system, hosted RAG service or automatic document-ingestion platform.

## Decisions required before sale
- Confirm SOWL Tech's ownership and redistribution rights for all included code, templates and dependencies.
- Select and approve the customer licence; do not assume an existing MIT notice grants rights to every included asset.
- Approve product price, VAT treatment, refund policy and support scope.
- Approve a customer-facing privacy notice and any required data-processing terms.
- Select a payment and digital-delivery provider and connect the correct business account.
- Decide how download links are protected, expire and are reissued.
- Prepare versioning, changelog, checksum and security-update process.

## Purchase-to-install acceptance test
1. Make a controlled test purchase using the chosen provider's test mode.
2. Confirm payment success is verified server-side by the provider integration.
3. Confirm exactly one entitlement/delivery is created for the order.
4. Download the archive using the customer flow.
5. Verify the SHA-256 checksum.
6. Install on a clean macOS or Linux environment.
7. Run the included tests and a sample-vault retrieval.
8. Confirm no private SOWL Tech vault data is in the archive.
9. Test refund, failed-payment and support procedures.

Do not store card details. Do not grant entitlement based only on a browser redirect or an unverified client-side claim.

## Release approval
Paid release requires completed engineering, security, licence, privacy, payment, fulfilment and independent-customer acceptance gates. A passing unit suite alone is insufficient.
