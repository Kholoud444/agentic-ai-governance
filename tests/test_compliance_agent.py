# ============================================================
# COMPLIANCE AGENT TEST
# Agentic AI Governance & Compliance System
# ============================================================

import json
from pathlib import Path
from collections import Counter

from core.state import GovernanceState
from agents.project_assessment_agent import ProjectAssessmentAgent
from agents.risk_assessment_agent import RiskAssessmentAgent
from agents.compliance_agent import ComplianceAgent


BASE_DIR = Path(__file__).resolve().parent.parent


def main():

    # STEP 1 - Load sample project

    with open(
        BASE_DIR / "data" / "recruitment_system.json",
        encoding="utf-8"
    ) as file:

        project_data = json.load(file)

    state = GovernanceState(
        project_data=project_data
    )

    # STEP 2 - Execute agents sequentially

    agent_classes = [
        ProjectAssessmentAgent,
        RiskAssessmentAgent,
        ComplianceAgent
    ]

    for agent_class in agent_classes:

        agent = agent_class()

        print(f"\n[RUNNING] {agent.name}", flush=True)

        if not agent.run(state):

            print(f"[FAIL] {agent.name}")
            print(state.errors)

            return 1

        print(f"[PASS] {agent.name}", flush=True)

    # STEP 3 - Calculate assessment summary

    summary = Counter(
        finding["status"]
        for finding in state.compliance_findings
    )

    # STEP 4 - Display detailed findings

    print("\nCompliance Findings:")

    print(json.dumps(
        state.compliance_findings,
        indent=2,
        ensure_ascii=False
    ))

    # STEP 5 - Display compliance summary

    print("\n" + "=" * 50)
    print("COMPLIANCE ASSESSMENT SUMMARY")
    print("=" * 50)

    print("Project:", state.project_data["project_name"])
    print("Status:", state.status)
    print("Risk Category:", state.risk_assessment["risk_category"])

    print(
        "Total Controls:",
        len(state.compliance_findings)
    )

    for status, count in summary.items():
        print(f"{status}: {count}")

    # STEP 6 - Display execution logs

    print("\nExecution Logs:")

    for log in state.logs:
        print(log)

    print("\nCompliance Agent Test: SUCCESS")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
