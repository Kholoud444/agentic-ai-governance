# ============================================================
# GOVERNANCE REVIEWER AGENT TEST
# Agentic AI Governance & Compliance System
# ============================================================

import json
from pathlib import Path

from core.state import GovernanceState
from agents.project_assessment_agent import ProjectAssessmentAgent
from agents.risk_assessment_agent import RiskAssessmentAgent
from agents.compliance_agent import ComplianceAgent
from agents.governance_reviewer_agent import GovernanceReviewerAgent


BASE_DIR = Path(__file__).resolve().parent.parent


def main():

    # STEP 1 - Load project information

    with open(
        BASE_DIR / "data" / "recruitment_system.json",
        encoding="utf-8"
    ) as file:

        project_data = json.load(file)

    state = GovernanceState(
        project_data=project_data
    )

    # STEP 2 - Execute all four agents

    agent_classes = [
        ProjectAssessmentAgent,
        RiskAssessmentAgent,
        ComplianceAgent,
        GovernanceReviewerAgent
    ]

    for agent_class in agent_classes:

        agent = agent_class()

        print(f"\n[RUNNING] {agent.name}", flush=True)

        if not agent.run(state):

            print(f"[FAIL] {agent.name}")
            print(state.errors)

            return 1

        print(f"[PASS] {agent.name}", flush=True)

    # STEP 3 - Display reviewer feedback

    print("\nGOVERNANCE REVIEW")

    print(json.dumps(
        state.reviewer_feedback,
        indent=2,
        ensure_ascii=False
    ))

    print("\nFinal Status:", state.status)

    print(
        "Human Review Required:",
        state.human_review_required
    )

    # STEP 4 - Display execution logs

    print("\nExecution Logs:")

    for log in state.logs:
        print(log)

    print("\nGovernance Reviewer Agent Test: SUCCESS")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
