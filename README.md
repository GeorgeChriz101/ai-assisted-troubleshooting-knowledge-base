# AI-Assisted Troubleshooting Knowledge Base

A technical-support knowledge base that demonstrates how AI-generated troubleshooting guidance can be reviewed against structured runbooks before being used in customer support.

The project covers simulated accounting integration, VoIP, and SMS incidents and emphasizes evidence-based troubleshooting, human review, and safe escalation.

## Project Scope

The knowledge base includes six technical support guides:

1. Invoice Sync Failure
2. Payment Sync Failure
3. Phone Registration Failure
4. VoIP Call Quality Issue
5. SMS Delivery Failure
6. Inbound SMS Missing

Each guide includes:

- Symptoms
- Expected behavior
- Diagnostic checks
- Recovery options
- Unsupported actions
- Escalation criteria
- Engineering handoff guidance

## AI Review Workflow

The project evaluates simulated AI troubleshooting recommendations using the following process:

Incident Scenario
→ AI Recommendation
→ Documentation Comparison
→ Accuracy Review
→ Risk Review
→ Human Review Decision
→ Approve or Reject

## Synthetic Incident Scenarios

Six incident scenarios are included across:

- Accounting integrations
- VoIP
- SMS

Each scenario contains:

- Issue
- Error code
- Customer impact
- Expected diagnostic check
- Escalation condition

## AI Recommendation Review

AI recommendations are evaluated for:

- Accuracy
- Documentation support
- Operational risk
- Unsupported assumptions
- Security implications
- Need for human review

Recommendations may be:

- Approved
- Rejected

## Examples of Rejected Guidance

Examples include:

- Repeatedly retrying invoice synchronization without investigation
- Permanently disabling a firewall to restore VoIP
- Sending hundreds of SMS retries during rate limiting
- Assigning blame to a carrier without evidence

## Human Review

Human review is required when:

- Guidance is unsupported
- Risk is Medium or High
- Root cause is uncertain
- Production changes are suggested
- Security controls could be affected

## Repository Structure

guides/
Contains the six troubleshooting runbooks.

data/scenarios/
Contains synthetic technical incident scenarios.

data/reviews/
Contains reviewed AI recommendations and review results.

docs/
Contains AI-review methodology and safety guidance.

templates/
Contains reusable runbook and engineering-escalation templates.

reports/
Contains the Excel review report.

scripts/
Contains scenario, review, and reporting automation.

tests/
Contains project validation tests.

## Files

### Troubleshooting Guides

- guides/accounting/invoice_sync_failure.md
- guides/accounting/payment_sync_failure.md
- guides/voip/phone_registration_failure.md
- guides/voip/call_quality_issue.md
- guides/sms/sms_delivery_failure.md
- guides/sms/inbound_sms_missing.md

### Templates

- templates/human_reviewed_runbook_template.md
- templates/engineering_escalation_template.md

### Documentation

- docs/ai_review_methodology.md
- docs/ai_safety_rules.md

## Run the Project

Activate the environment:

    source .venv/bin/activate

Build incident scenarios:

    python scripts/build_scenarios.py

Evaluate AI recommendations:

    python scripts/evaluate_ai_responses.py

Build the Excel report:

    python scripts/build_review_report.py

Run automated tests:

    pytest -v

## Excel Report

The reporting workflow generates:

reports/ai_troubleshooting_review_report.xlsx

Workbook tabs include:

- Executive Summary
- Incident Scenarios
- AI Reviews
- Risk Summary
- Scenario Summary
- Full Review Evidence

## Key Learning

AI can help accelerate technical troubleshooting, but generated instructions should not be treated as automatically correct.

Reliable technical support requires:

- Evidence
- Reproducibility
- Documentation
- Risk awareness
- Appropriate escalation
- Human judgment

The strongest use of AI in support is as an assistant to structured troubleshooting rather than as an uncontrolled decision-maker.

## Technologies

- ChatGPT
- Markdown
- Python
- pandas
- Excel
- openpyxl
- pytest
- Git

## Portfolio Context

This project was created as a technical-solutions portfolio exercise focused on AI-assisted support, troubleshooting documentation, response-quality evaluation, risk review, and human-controlled escalation.
