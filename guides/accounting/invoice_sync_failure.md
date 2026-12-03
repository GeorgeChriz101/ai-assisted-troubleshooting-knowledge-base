# Invoice Sync Failure

## Purpose

Use this guide when an invoice created in the field-service platform does not successfully synchronize with the connected accounting system.

## Symptoms

Common symptoms include:

- Invoice remains pending synchronization
- Accounting system does not contain the invoice
- Customer reports financial information is missing
- Synchronization repeatedly fails
- SYNC-400 or SYNC-409 error appears

## Expected Behavior

A valid invoice should synchronize to the accounting platform with:

- Correct invoice ID
- Customer mapping
- Service amount
- Tax information
- Invoice total
- Invoice date

## Diagnostic Checks

### 1. Capture the Failure

Record:

- Invoice ID
- Customer ID
- Timestamp
- Integration name
- Error code
- Error message

### 2. Verify Authentication

Confirm:

- Integration is connected
- Credentials are valid
- Access token has not expired

### 3. Check Customer Mapping

Verify that the customer exists in both systems.

Confirm that identifiers have not changed.

### 4. Validate Invoice Values

Check:

- Service amount
- Tax code
- Tax amount
- Invoice total
- Invoice date

### 5. Review Duplicate State

Determine whether the invoice already exists in the destination system.

Repeated retries may create duplicate-record conflicts.

## Recovery Options

Depending on the cause:

- Correct invalid invoice data
- Refresh expired integration credentials
- Correct customer mapping
- Correct tax mapping
- Remove duplicate synchronization state
- Retry synchronization after validation

## Do Not

Do not repeatedly retry synchronization without determining why it failed.

Repeated retries can create duplicate records.

## Escalate When

Escalate when:

- Valid data continues to fail
- Multiple customers are affected
- Synchronization failures increase suddenly
- Code-level investigation is required
- Destination API behavior appears incorrect

## Engineering Handoff

Include:

- Invoice ID
- Customer ID
- Error code
- Exact error message
- Reproduction steps
- Troubleshooting already completed
- Example successful and failed records
