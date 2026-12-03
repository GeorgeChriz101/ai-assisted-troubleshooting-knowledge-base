# SMS Delivery Failure

## Purpose

Use this guide when an outbound SMS message is not delivered successfully.

## Symptoms

- Message remains pending
- Customer never receives message
- SMS-400 response
- SMS-429 response
- Provider rejection

## Expected Behavior

A valid message should be accepted by the messaging provider and routed to the destination number.

## Diagnostic Checks

### 1. Validate Destination Number

Confirm:

- Correct number
- Correct country code
- Supported number format

### 2. Review Provider Response

Capture:

- Timestamp
- Message ID
- Error code
- Provider response

### 3. Check Rate Limiting

Multiple SMS-429 responses may indicate throttling.

### 4. Check Sender Configuration

Verify that the sending number or messaging identity is configured correctly.

### 5. Determine Scope

Check whether failures affect:

- One recipient
- One carrier
- One customer
- Many customers

## Recovery Options

- Correct phone number format
- Retry after rate-limit window
- Correct sender configuration
- Retry after provider recovery

## Do Not

Do not repeatedly resend messages without understanding the failure.

Repeated retries can increase rate limiting.

## Escalate When

Escalate when:

- Multiple customers are affected
- Provider rejections persist
- Configuration is correct
- Carrier-specific problems are suspected

## Engineering Handoff

Include:

- Message ID
- Sender
- Destination
- Timestamp
- Error code
- Provider response
