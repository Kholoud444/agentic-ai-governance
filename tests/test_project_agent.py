# ============================================================
# PROJECT ASSESSMENT AGENT TEST
# Agentic AI Governance & Compliance System
# ============================================================

import json
from pathlib import Path

from core.state import GovernanceState
from agents.project_assessment_agent import ProjectAssessmentAgent


BASE_DIR = Path(__file__).resolve().parent.parent


def main():

    # STEP 1 - Load sample AI project

    with open(
        BASE_DIR / "data" / "recruitment_system.json",
        encoding="utf-8"
    ) as file:

        project_data = json.load(file)

    # STEP 2 - Initialize shared state

    state = GovernanceState(
        project_data=project_data
    )

    # STEP 3 - Initialize and run agent

    agent = ProjectAssessmentAgent()

    success = agent.run(state)

    # STEP 4 - Handle execution failure

    if not success:

        print("[FAIL] Project Assessment Agent")
        print(state.errors)

        return 1

    # STEP 5 - Display results

    print("[PASS] Project Assessment Agent")

    print("\nStatus:", state.status)

    print("\nProject Analysis:")

    print(json.dumps(
        state.project_analysis,
        indent=2,
        ensure_ascii=False
    ))

    print("\nExecution Logs:")

    for log in state.logs:
        print(log)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
