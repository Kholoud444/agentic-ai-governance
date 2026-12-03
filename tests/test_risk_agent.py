# ============================================================
# RISK ASSESSMENT AGENT TEST
# Agentic AI Governance & Compliance System
# ============================================================

import json
from pathlib import Path

from core.state import GovernanceState
from agents.project_assessment_agent import ProjectAssessmentAgent
from agents.risk_assessment_agent import RiskAssessmentAgent


BASE_DIR = Path(__file__).resolve().parent.parent


def main():

    # STEP 1 - Load project data

    with open(
        BASE_DIR / "data" / "recruitment_system.json",
        encoding="utf-8"
    ) as file:

        project_data = json.load(file)

    state = GovernanceState(
        project_data=project_data
    )

    # STEP 2 - Execute Project Assessment Agent

    project_agent = ProjectAssessmentAgent()

    if not project_agent.run(state):

        print("[FAIL] Project Assessment Agent")
        print(state.errors)

        return 1

    print("[PASS] Project Assessment Agent")

    # STEP 3 - Execute Risk Assessment Agent

    risk_agent = RiskAssessmentAgent()

    if not risk_agent.run(state):

        print("[FAIL] Risk Assessment Agent")
        print(state.errors)

        return 1

    print("[PASS] Risk Assessment Agent")

    # STEP 4 - Display results

    print("\nStatus:", state.status)

    print("\nRisk Assessment:")

    print(json.dumps(
        state.risk_assessment,
        indent=2,
        ensure_ascii=False
    ))

    print("\nExecution Logs:")

    for log in state.logs:
        print(log)


    return 0


if __name__ == "__main__":
    raise SystemExit(main())
