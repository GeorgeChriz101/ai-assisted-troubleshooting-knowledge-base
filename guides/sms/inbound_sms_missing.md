# Inbound SMS Missing

## Purpose

Use this guide when a customer sends an SMS message but the message does not appear in the application.

## Symptoms

- Sender confirms message was sent
- Application does not display inbound message
- Only certain numbers are affected
- Inbound messages are delayed

## Expected Behavior

Inbound SMS should be received by the messaging provider and delivered to the application.

## Diagnostic Checks

### 1. Capture Message Information

Collect:

- Sending number
- Receiving number
- Approximate timestamp
- Message content type

### 2. Verify Receiving Number

Confirm the destination number is:

- Active
- SMS enabled
- Correctly assigned

### 3. Review Provider Records

Determine whether the provider received the inbound message.

### 4. Review Application Processing

If provider delivery succeeded, determine whether the application processed the inbound event.

### 5. Determine Scope

Check whether the issue affects:

- One sender
- One carrier
- One receiving number
- Multiple customers

## Recovery Options

- Correct number assignment
- Correct messaging configuration
- Retry after provider recovery
- Reprocess inbound event when supported

## Escalate When

Escalate when:

- Provider shows delivery but application does not
- Multiple inbound messages are missing
- Application event processing appears to fail

## Engineering Handoff

Include:

- Sender
- Receiver
- Timestamp
- Provider status
- Application behavior
- Reproduction evidence
