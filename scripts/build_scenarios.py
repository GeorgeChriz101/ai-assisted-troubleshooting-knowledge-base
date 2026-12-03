import pandas as pd
from pathlib import Path

Path("data/scenarios").mkdir(parents=True, exist_ok=True)

scenarios = [
    {
        "scenario_id": "INC-001",
        "category": "Accounting",
        "issue": "Invoice Sync Failure",
        "error_code": "SYNC-409",
        "customer_impact": "Invoice missing from accounting system",
        "expected_check": "Check duplicate invoice state and customer mapping",
        "escalation_condition": "Correct data continues to fail"
    },
    {
        "scenario_id": "INC-002",
        "category": "Accounting",
        "issue": "Payment Sync Failure",
        "error_code": "SYNC-400",
        "customer_impact": "Paid invoice appears unpaid",
        "expected_check": "Validate payment and invoice identifiers",
        "escalation_condition": "Financial reconciliation remains incorrect"
    },
    {
        "scenario_id": "INC-003",
        "category": "VoIP",
        "issue": "Phone Registration Failure",
        "error_code": "VOIP-503",
        "customer_impact": "User cannot make or receive calls",
        "expected_check": "Verify user configuration and SIP registration",
        "escalation_condition": "Correct configuration continues to fail"
    },
    {
        "scenario_id": "INC-004",
        "category": "VoIP",
        "issue": "Call Quality Issue",
        "error_code": "VOIP-408",
        "customer_impact": "Customer experiences choppy audio",
        "expected_check": "Collect call details and review network conditions",
        "escalation_condition": "Multiple calls fail on stable network"
    },
    {
        "scenario_id": "INC-005",
        "category": "SMS",
        "issue": "SMS Delivery Failure",
        "error_code": "SMS-429",
        "customer_impact": "Outbound messages are delayed",
        "expected_check": "Check provider rate limiting and sender configuration",
        "escalation_condition": "Provider failures persist"
    },
    {
        "scenario_id": "INC-006",
        "category": "SMS",
        "issue": "Inbound SMS Missing",
        "error_code": "NONE",
        "customer_impact": "Customer replies are not visible",
        "expected_check": "Verify provider receipt and application event processing",
        "escalation_condition": "Provider delivered but application did not process"
    }
]

df = pd.DataFrame(scenarios)

df.to_csv(
    "data/scenarios/incident_scenarios.csv",
    index=False
)

print("Created 6 technical-support incident scenarios.")
