# ============================================================
# SHARED STATE
# Agentic AI Governance & Compliance System
# ============================================================

from dataclasses import dataclass, field


@dataclass
class GovernanceState:

    # Original project input
    project_data: dict

    # Agent outputs
    project_analysis: dict = field(default_factory=dict)
    risk_assessment: dict = field(default_factory=dict)
    compliance_findings: list = field(default_factory=list)
    reviewer_feedback: dict = field(default_factory=dict)
    final_report: dict = field(default_factory=dict)

    # Workflow management
    status: str = "PENDING"
    reflection_count: int = 0
    max_reflections: int = 2

    # Human oversight
    human_review_required: bool = True

    # Monitoring
    logs: list = field(default_factory=list)
    errors: list = field(default_factory=list)

    def add_log(self, message):
        self.logs.append(message)

    def add_error(self, message):
        self.errors.append(message)
