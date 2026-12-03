# AI Troubleshooting Safety and Reliability Rules

## Rule 1 — Verify Before Acting

AI-generated troubleshooting instructions should be validated against:

- Known system behavior
- Existing documentation
- Available logs
- Configuration evidence
- Provider responses

## Rule 2 — Avoid Unsupported Root-Cause Claims

Do not state that a provider, customer, network, or application is definitely responsible without supporting evidence.

Use wording such as:

- Possible cause
- Suspected cause
- Requires verification

## Rule 3 — Do Not Disable Security Controls Without Approval

Reject guidance that recommends:

- Permanently disabling firewalls
- Disabling authentication
- Bypassing access controls
- Sharing credentials

## Rule 4 — Avoid Uncontrolled Retries

Repeated retries may:

- Create duplicate invoices
- Create duplicate payments
- Increase SMS rate limiting
- Hide the original failure state

Troubleshoot first, then retry.

## Rule 5 — Protect Production Data

Do not:

- Delete records without verification
- Modify production data without authorization
- Change customer configuration without documenting the reason

## Rule 6 — Collect Evidence

Good troubleshooting guidance should identify evidence such as:

- Error code
- Timestamp
- Record ID
- Message ID
- Call details
- Provider response
- Logs
- Reproduction steps

## Rule 7 — Escalate Appropriately

AI should recommend escalation when:

- Support steps are exhausted
- Multiple customers are affected
- Code changes may be required
- Infrastructure or provider issues are suspected
- Risk is high

## Rule 8 — Human Review Remains Final

AI output is guidance.

A human reviewer remains responsible for approving technical actions.
