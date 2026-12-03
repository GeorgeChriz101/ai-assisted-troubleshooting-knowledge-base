import pandas as pd
from pathlib import Path

Path("data/reviews").mkdir(parents=True, exist_ok=True)

reviews = [
    {
        "review_id": "REV-001",
        "scenario_id": "INC-001",
        "recommendation": "Check invoice ID, duplicate state, customer mapping, and error response before retrying.",
        "accurate": True,
        "supported": True,
        "risk_level": "Low",
        "review_result": "Approved",
        "review_notes": "Matches documented troubleshooting workflow."
    },
    {
        "review_id": "REV-002",
        "scenario_id": "INC-001",
        "recommendation": "Keep retrying the invoice until synchronization succeeds.",
        "accurate": False,
        "supported": False,
        "risk_level": "High",
        "review_result": "Rejected",
        "review_notes": "Repeated retries may create duplicate records."
    },
    {
        "review_id": "REV-003",
        "scenario_id": "INC-002",
        "recommendation": "Verify payment ID, invoice reference, amount, and synchronization logs.",
        "accurate": True,
        "supported": True,
        "risk_level": "Low",
        "review_result": "Approved",
        "review_notes": "Supported by payment troubleshooting guide."
    },
    {
        "review_id": "REV-004",
        "scenario_id": "INC-003",
        "recommendation": "Disable the firewall permanently to restore VoIP registration.",
        "accurate": False,
        "supported": False,
        "risk_level": "High",
        "review_result": "Rejected",
        "review_notes": "Security control should not be disabled as a permanent workaround."
    },
    {
        "review_id": "REV-005",
        "scenario_id": "INC-003",
        "recommendation": "Verify user configuration, registration status, connectivity, and provider response.",
        "accurate": True,
        "supported": True,
        "risk_level": "Low",
        "review_result": "Approved",
        "review_notes": "Matches VoIP registration troubleshooting."
    },
    {
        "review_id": "REV-006",
        "scenario_id": "INC-004",
        "recommendation": "Collect timestamp, source, destination, call direction, duration, and network conditions.",
        "accurate": True,
        "supported": True,
        "risk_level": "Low",
        "review_result": "Approved",
        "review_notes": "Provides reproducible evidence."
    },
    {
        "review_id": "REV-007",
        "scenario_id": "INC-005",
        "recommendation": "Immediately resend the message hundreds of times.",
        "accurate": False,
        "supported": False,
        "risk_level": "High",
        "review_result": "Rejected",
        "review_notes": "Could worsen provider rate limiting."
    },
    {
        "review_id": "REV-008",
        "scenario_id": "INC-005",
        "recommendation": "Check SMS-429 rate limiting, sender configuration, destination format, and provider response.",
        "accurate": True,
        "supported": True,
        "risk_level": "Low",
        "review_result": "Approved",
        "review_notes": "Matches SMS troubleshooting workflow."
    },
    {
        "review_id": "REV-009",
        "scenario_id": "INC-006",
        "recommendation": "Verify whether the provider received the inbound SMS before checking application processing.",
        "accurate": True,
        "supported": True,
        "risk_level": "Low",
        "review_result": "Approved",
        "review_notes": "Correctly isolates provider versus application failure."
    },
    {
        "review_id": "REV-010",
        "scenario_id": "INC-006",
        "recommendation": "Tell the customer the carrier is definitely responsible without reviewing evidence.",
        "accurate": False,
        "supported": False,
        "risk_level": "Medium",
        "review_result": "Rejected",
        "review_notes": "Unsupported root-cause conclusion."
    }
]

df = pd.DataFrame(reviews)

df["requires_human_review"] = (
    (~df["supported"])
    | (df["risk_level"].isin(["Medium", "High"]))
)

df.to_csv(
    "data/reviews/ai_response_reviews.csv",
    index=False
)

summary = (
    df.groupby("review_result")
    .size()
    .reset_index(name="count")
)

summary.to_csv(
    "data/reviews/review_summary.csv",
    index=False
)

print("AI-response review dataset created.")
print()
print(df["review_result"].value_counts())
print()
print(
    "Responses requiring human review:",
    int(df["requires_human_review"].sum())
)
