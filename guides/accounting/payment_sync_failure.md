# Payment Sync Failure

## Purpose

Use this guide when a payment is recorded in one system but is missing or incorrect in the connected accounting system.

## Symptoms

- Invoice appears paid in one system but unpaid in another
- Payment record is missing
- Payment amount does not match invoice
- Duplicate payment appears
- Payment synchronization repeatedly fails

## Expected Behavior

A payment should be associated with the correct invoice and contain:

- Unique payment ID
- Correct invoice ID
- Correct payment amount
- Valid payment date
- Supported payment method

## Diagnostic Checks

### 1. Verify Invoice

Confirm that the invoice exists in both systems.

### 2. Verify Payment Record

Check:

- Payment ID
- Invoice ID
- Payment amount
- Payment date
- Payment method

### 3. Compare Amounts

Compare the payment amount with the invoice total.

### 4. Check Duplicate Payments

Search for another payment using the same:

- Payment ID
- Invoice ID
- Amount

### 5. Review Synchronization Logs

Capture:

- Timestamp
- API response
- Error code
- Integration response

## Recovery Options

- Correct invoice reference
- Correct payment amount
- Resolve duplicate payment
- Refresh credentials
- Retry synchronization after validation

## Escalate When

Escalate when:

- Payment data is correct but synchronization fails
- Duplicate financial records are being created
- Several customers are affected
- Financial reconciliation is impacted

## Engineering Handoff

Include:

- Payment ID
- Invoice ID
- Amount
- Timestamp
- Error response
- Reproduction steps
- Troubleshooting completed
