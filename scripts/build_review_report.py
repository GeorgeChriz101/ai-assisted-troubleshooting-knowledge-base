from pathlib import Path
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

SCENARIOS = Path("data/scenarios/incident_scenarios.csv")
REVIEWS = Path("data/reviews/ai_response_reviews.csv")
OUTPUT = Path("reports/ai_troubleshooting_review_report.xlsx")

scenarios = pd.read_csv(SCENARIOS)
reviews = pd.read_csv(REVIEWS)

merged = reviews.merge(
    scenarios,
    on="scenario_id",
    how="left"
)

summary = pd.DataFrame([
    ["Incident Scenarios", len(scenarios)],
    ["AI Recommendations Reviewed", len(reviews)],
    ["Approved", int((reviews["review_result"] == "Approved").sum())],
    ["Rejected", int((reviews["review_result"] == "Rejected").sum())],
    ["Human Review Required", int(reviews["requires_human_review"].sum())],
    ["High Risk Recommendations", int((reviews["risk_level"] == "High").sum())],
    ["Medium Risk Recommendations", int((reviews["risk_level"] == "Medium").sum())],
    ["Low Risk Recommendations", int((reviews["risk_level"] == "Low").sum())],
])

risk_summary = (
    reviews.groupby(["risk_level", "review_result"])
    .size()
    .reset_index(name="count")
)

scenario_summary = (
    merged.groupby(["category", "issue"])
    .agg(
        recommendations_reviewed=("review_id", "count"),
        approved=("review_result", lambda x: (x == "Approved").sum()),
        rejected=("review_result", lambda x: (x == "Rejected").sum()),
        human_review_required=("requires_human_review", "sum")
    )
    .reset_index()
)

with pd.ExcelWriter(OUTPUT, engine="openpyxl") as writer:
    summary.to_excel(
        writer,
        sheet_name="Executive Summary",
        index=False,
        header=["Metric", "Value"]
    )

    scenarios.to_excel(
        writer,
        sheet_name="Incident Scenarios",
        index=False
    )

    reviews.to_excel(
        writer,
        sheet_name="AI Reviews",
        index=False
    )

    risk_summary.to_excel(
        writer,
        sheet_name="Risk Summary",
        index=False
    )

    scenario_summary.to_excel(
        writer,
        sheet_name="Scenario Summary",
        index=False
    )

    merged.to_excel(
        writer,
        sheet_name="Full Review Evidence",
        index=False
    )

wb = load_workbook(OUTPUT)

header_fill = PatternFill("solid", fgColor="1F4E78")
header_font = Font(color="FFFFFF", bold=True)

approved_fill = PatternFill("solid", fgColor="D9EAD3")
rejected_fill = PatternFill("solid", fgColor="F4CCCC")
medium_fill = PatternFill("solid", fgColor="FFF2CC")

for ws in wb.worksheets:
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    for col_cells in ws.columns:
        max_len = 0
        col_letter = get_column_letter(col_cells[0].column)

        for cell in col_cells:
            if cell.value is not None:
                max_len = max(max_len, len(str(cell.value)))

        ws.column_dimensions[col_letter].width = min(
            max(max_len + 2, 12),
            55
        )

for sheet_name in ["AI Reviews", "Full Review Evidence"]:
    ws = wb[sheet_name]

    headers = {
        cell.value: cell.column
        for cell in ws[1]
    }

    result_col = headers.get("review_result")
    risk_col = headers.get("risk_level")

    for row in range(2, ws.max_row + 1):
        if result_col:
            cell = ws.cell(row=row, column=result_col)

            if cell.value == "Approved":
                cell.fill = approved_fill
            elif cell.value == "Rejected":
                cell.fill = rejected_fill

        if risk_col:
            cell = ws.cell(row=row, column=risk_col)

            if cell.value == "High":
                cell.fill = rejected_fill
            elif cell.value == "Medium":
                cell.fill = medium_fill
            elif cell.value == "Low":
                cell.fill = approved_fill

summary_ws = wb["Executive Summary"]
summary_ws.column_dimensions["A"].width = 34
summary_ws.column_dimensions["B"].width = 20

wb.save(OUTPUT)

print(f"Created: {OUTPUT}")
print()
print("Review Summary:")
print(summary.to_string(index=False))
