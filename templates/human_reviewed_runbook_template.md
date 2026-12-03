# Human-Reviewed Troubleshooting Runbook Template

## Issue Title

Provide a clear technical issue name.

## Purpose

Describe when this runbook should be used.

## Symptoms

List the common symptoms reported by the user or observed by support.

## Expected Behavior

Describe what should normally happen when the system is functioning correctly.

## Initial Information to Collect

Capture:

- Customer or account identifier
- Ticket ID
- Timestamp
- Error code
- Error message
- Affected workflow
- Environment
- Scope of impact

## Diagnostic Checks

### Check 1

Describe the first validation step.

Expected result:

Describe what support should expect to see.

### Check 2

Describe the second validation step.

Expected result:

Describe the expected result.

### Check 3

Describe any additional configuration, provider, application, or network check.

## Recovery Options

List only supported recovery actions.

Examples:

- Correct invalid configuration
- Refresh expired credentials
- Retry after validating source data
- Reprocess a failed event when supported
- Correct identifier mapping

## Unsafe or Unsupported Actions

Document actions that should not be recommended.

Examples:

- Permanently disabling security controls
- Repeated uncontrolled retries
- Deleting production records without verification
- Making unsupported root-cause claims
- Changing customer configuration without evidence

## Escalation Criteria

Escalate when:

- Valid troubleshooting steps do not resolve the issue
- Multiple customers are affected
- Code-level investigation is required
- Infrastructure or provider failure is suspected
- Financial or customer-impact risk is significant

## Engineering Handoff

Include:

- Ticket ID
- Customer/account ID
- Error code
- Exact error message
- Timestamp
- Expected behavior
- Actual behavior
- Reproduction steps
- Troubleshooting completed
- Logs or provider response
- Suspected cause
- Requested engineering action

## AI Assistance Review

If AI-generated guidance is used, verify:

- Is the recommendation supported by known documentation?
- Does it match the observed evidence?
- Could it create additional risk?
- Does it make an unsupported root-cause claim?
- Does it recommend bypassing security or safety controls?
- Does it require human approval?

## Human Approval

Reviewer:

Date:

Decision:

- Approved
- Approved with changes
- Rejected

Review Notes:
