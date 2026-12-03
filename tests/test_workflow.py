# ============================================================
# GOVERNANCE WORKFLOW TEST
# Agentic AI Governance & Compliance System
# ============================================================

import json
from pathlib import Path

from core.state import GovernanceState
from workflows.governance_workflow import GovernanceWorkflow


BASE_DIR = Path(__file__).resolve().parent.parent


def main():

    # STEP 1 - Load project data

    with open(
        BASE_DIR / "data" / "recruitment_system.json",
        encoding="utf-8"
    ) as file:

        project_data = json.load(file)

    # STEP 2 - Initialize shared state

    state = GovernanceState(
        project_data=project_data
    )

    # Limit reflections during initial testing

    state.max_reflections = 1

    # STEP 3 - Run complete workflow

    workflow = GovernanceWorkflow()

    success = workflow.run(state)

    if not success:

        print("\nWorkflow Test: FAILED")
        print(state.errors)

        return 1

    # STEP 4 - Display final results

    report = state.final_report

    print("\n" + "=" * 60)
    print("FINAL GOVERNANCE ASSESSMENT")
    print("=" * 60)

    print("Project:", report["project_name"])

    print("Risk Category:",
          report["risk_assessment"]["risk_category"])

    print("Workflow Status:",
          report["workflow_status"])

    print("Total Controls:",
          report["total_controls"])

    print("\nCompliance Summary:")

    for status, count in report[
        "compliance_summary"
    ].items():

        print(f"{status}: {count}")

    print("\nReflection Iterations:",
          report["reflection_iterations"])

    print("Review Decision:",
          report["reviewer_feedback"]["review_decision"])

    print("Human Review Required:",
          report["human_review_required"])

    print("Deployment Authorized:",
          report["deployment_authorized"])

    # STEP 5 - Display review history

    print("\nREVIEW HISTORY")

    for item in report["review_history"]:

        print(
            "Round:",
            item["round"],
            "| Decision:",
            item["reviewer_feedback"]["review_decision"]
        )

    # STEP 6 - Verify essential safeguards

    assert report["total_controls"] == 14

    assert report["human_review_required"] is True

    assert report["deployment_authorized"] is False

    assert state.reflection_count <= state.max_reflections

    # STEP 7 - Save assessment report

    report_dir = BASE_DIR / "reports"

    report_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    report_path = (
        report_dir / "governance_workflow_test.json"
    )

    with open(
        report_path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            report,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("\nReport saved to:", report_path)

    print("\nGovernance Workflow Test: SUCCESS")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
