from pathlib import Path
import pandas as pd

SCENARIOS = Path("data/scenarios/incident_scenarios.csv")
REVIEWS = Path("data/reviews/ai_response_reviews.csv")


def test_six_incident_scenarios():
    df = pd.read_csv(SCENARIOS)
    assert len(df) == 6


def test_six_troubleshooting_guides():
    guide_files = list(Path("guides").rglob("*.md"))
    assert len(guide_files) == 6


def test_reviews_exist():
    df = pd.read_csv(REVIEWS)
    assert len(df) >= 6


def test_approved_and_rejected_exist():
    df = pd.read_csv(REVIEWS)

    results = set(df["review_result"])

    assert "Approved" in results
    assert "Rejected" in results


def test_human_review_logic():
    df = pd.read_csv(REVIEWS)

    risky = df[
        df["risk_level"].isin(["Medium", "High"])
    ]

    assert risky["requires_human_review"].all()


def test_unsupported_guidance_requires_review():
    df = pd.read_csv(REVIEWS)

    unsupported = df[df["supported"] == False]

    assert unsupported["requires_human_review"].all()


def test_high_risk_recommendations_are_rejected():
    df = pd.read_csv(REVIEWS)

    high_risk = df[df["risk_level"] == "High"]

    assert (high_risk["review_result"] == "Rejected").all()


def test_template_exists():
    assert Path(
        "templates/human_reviewed_runbook_template.md"
    ).exists()


def test_escalation_template_exists():
    assert Path(
        "templates/engineering_escalation_template.md"
    ).exists()
