# AI Troubleshooting Review Methodology

## Objective

This project evaluates AI-generated technical troubleshooting guidance before it is accepted into a support workflow.

The purpose is not to treat AI output as automatically correct.

Instead, each recommendation is reviewed for:

- Accuracy
- Documentation support
- Operational risk
- Evidence
- Escalation requirements

## Review Workflow

1. Define a synthetic technical incident.
2. Compare the recommendation against the relevant runbook.
3. Determine whether the recommendation is technically supported.
4. Check whether it introduces security or operational risk.
5. Identify unsupported assumptions.
6. Assign a review decision.
7. Require human review for risky or unsupported guidance.

## Review Fields

Each AI recommendation includes:

- Review ID
- Scenario ID
- Recommendation
- Accurate
- Supported
- Risk Level
- Review Result
- Review Notes
- Human Review Requirement

## Decision Model

### Approved

Use when the recommendation:

- Matches the runbook
- Is supported by available evidence
- Does not introduce unnecessary risk
- Uses a reasonable troubleshooting sequence

### Rejected

Use when the recommendation:

- Contradicts the runbook
- Makes unsupported conclusions
- Creates security or operational risk
- Encourages repeated uncontrolled retries
- Recommends bypassing controls

## Human Review Requirement

Human review is required when:

- Guidance is unsupported
- Risk level is Medium or High
- Root cause is uncertain
- Production changes are suggested
- Security controls may be affected
- Customer financial or communication data may be affected

## Key Principle

AI should accelerate troubleshooting, not replace technical judgment.

The final recommendation remains subject to human validation.
