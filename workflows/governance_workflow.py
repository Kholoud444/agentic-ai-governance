# ============================================================
# GOVERNANCE WORKFLOW
# Agentic AI Governance & Compliance System
# ============================================================

from copy import deepcopy
from collections import Counter
from datetime import datetime, timezone

from core.state import GovernanceState
from agents.project_assessment_agent import ProjectAssessmentAgent
from agents.risk_assessment_agent import RiskAssessmentAgent
from agents.compliance_agent import ComplianceAgent
from agents.governance_reviewer_agent import GovernanceReviewerAgent

from guardrails.input_guardrails import InputGuardrails
from guardrails.output_guardrails import OutputGuardrails

from core.audit_logger import AuditLogger

class GovernanceWorkflow:

    def __init__(self):

        self.project_agent = ProjectAssessmentAgent()
        self.risk_agent = RiskAssessmentAgent()
        self.compliance_agent = ComplianceAgent()
        self.reviewer_agent = GovernanceReviewerAgent()

        self.review_history = []

        self.input_guardrails = InputGuardrails()
        self.output_guardrails = OutputGuardrails()

    # STEP 1 - Execute an individual agent

    def execute_agent(self, agent, state):

        print(f"\n[RUNNING] {agent.name}", flush=True)

        self.audit.log(
            "AGENT_STARTED",
            agent.name
        )

        started = self.audit.get_duration()

        success = agent.run(state)

        duration = round(
            self.audit.get_duration() - started,
            3
        )

        if not success:

            self.audit.log(
                "AGENT_FAILED",
                f"{agent.name} | Duration: {duration}s",
                level="ERROR"
            )

            print(f"[FAIL] {agent.name}", flush=True)

            return False

        self.audit.log(
            "AGENT_COMPLETED",
            f"{agent.name} | Duration: {duration}s"
        )

        print(f"[PASS] {agent.name}", flush=True)

        return True


    # STEP 2 - Execute the governance workflow

    def run(self, state):

        self.review_history = []

        state.status = "IN_PROGRESS"
        state.reflection_count = 0
        state.human_review_required = True
        state.reviewer_feedback = {}
        state.final_report = {}

        # AUDIT STEP 1 - Initialize audit session

        project_id = (
            state.project_data.get("project_id", "UNKNOWN")
            if isinstance(state.project_data, dict)
            else "UNKNOWN"
        )

        self.audit = AuditLogger(project_id)

        self.audit.log(
            "WORKFLOW_STARTED",
            "Governance assessment started."
        )


        state.add_log("Governance workflow started.")

                # SECURITY STEP 1 - Validate project input

        print("\n[SECURITY] Validating project input...",
              flush=True)

        input_result = self.input_guardrails.validate(
            state.project_data
        )

        for warning in input_result["warnings"]:

            state.add_log(f"Input warning: {warning}")

            print(f"[WARNING] {warning}", flush=True)

        if not input_result["valid"]:

            state.status = "INPUT_REJECTED"
            self.audit.log(
                "INPUT_REJECTED",
                "Input blocked by security guardrails.",
                level="WARNING"
            )

            state.human_review_required = True

            for error in input_result["errors"]:

                state.add_error(error)

                print(f"[BLOCKED] {error}", flush=True)

            state.add_log(
                "Workflow stopped by input guardrails."
            )

            return False

        state.add_log("Input security validation passed.")
        self.audit.log(
            "INPUT_VALIDATED",
            "Input security checks passed."
        )

        print("[PASS] Input Guardrails", flush=True)



        print("\n" + "=" * 60)
        print("AI GOVERNANCE ASSESSMENT WORKFLOW")
        print("=" * 60)

        print(
            "Project:",
            state.project_data["project_name"]
        )

        # STEP 3 - Understand the original project

        if not self.execute_agent(
            self.project_agent, state
        ):
            return False

        # STEP 4 - Assessment and reflection loop

        while True:

            print("\nAssessment Round:",
                  state.reflection_count + 1,
                  flush=True)

            # Risk assessment

            if not self.execute_agent(
                self.risk_agent, state
            ):
                return False

            # Compliance assessment

            if not self.execute_agent(
                self.compliance_agent, state
            ):
                return False

            # Critical review

            if not self.execute_agent(
                self.reviewer_agent, state
            ):
                return False

            decision = state.reviewer_feedback[
                "review_decision"
            ]

            # Preserve assessment history

            self.review_history.append({
                "round": state.reflection_count + 1,
                "risk_assessment": deepcopy(
                    state.risk_assessment
                ),
                "compliance_findings": deepcopy(
                    state.compliance_findings
                ),
                "reviewer_feedback": deepcopy(
                    state.reviewer_feedback
                )
            })

            print(
                "\n[REVIEW DECISION]",
                decision,
                flush=True
            )

            # STEP 5 - Conditional routing

            if decision == "ACCEPT":

                state.status = "ASSESSMENT_COMPLETED"

                state.add_log(
                    "Reviewer accepted assessment quality."
                )

                break

            # STEP 6 - Enforce reflection limit

            if state.reflection_count >= state.max_reflections:

                state.status = "HUMAN_REVIEW_REQUIRED"

                state.add_log(
                    "Maximum reflection limit reached. "
                    "Unresolved issues require human review."
                )

                print(
                    "\n[WARNING] Reflection limit reached.",
                    flush=True
                )

                break

            # STEP 7 - Repeat assessment using feedback

            state.reflection_count += 1

            state.add_log(
                f"Reflection iteration "
                f"{state.reflection_count} started."
            )

            print(
                f"\n[REFLECTION] Iteration "
                f"{state.reflection_count} of "
                f"{state.max_reflections}",
                flush=True
            )

            print(
                "Reassessing risks and compliance "
                "using reviewer feedback.",
                flush=True
            )

        # STEP 8 - Prepare final assessment data

        self.build_final_report(state)

                # SECURITY STEP 2 - Validate generated report

        print("\n[SECURITY] Validating assessment output...",
              flush=True)

        output_result = self.output_guardrails.validate(
            state
        )

        for warning in output_result["warnings"]:

            state.add_log(f"Output warning: {warning}")

            print(f"[WARNING] {warning}", flush=True)

        if not output_result["valid"]:

            state.status = "OUTPUT_REJECTED"
            self.audit.log(
                "OUTPUT_REJECTED",
                "Report blocked by output guardrails.",
                level="ERROR"
            )

            state.human_review_required = True

            for error in output_result["errors"]:

                state.add_error(error)

                print(f"[BLOCKED] {error}", flush=True)

            state.final_report = {}

            state.add_log(
                "Report blocked by output guardrails."
            )

            return False

        state.final_report["security_validation"] = {
            "input": input_result,
            "output": output_result
        }

        state.add_log("Output security validation completed.")
        self.audit.log(
            "OUTPUT_VALIDATED",
            output_result["security_status"]
        )

        print(
            "[SECURITY STATUS]",
            output_result["security_status"],
            flush=True
        )



        state.add_log("Governance workflow completed.")
        self.audit.log(
            "WORKFLOW_COMPLETED",
            f"Final status: {state.status}"
        )

        state.final_report["audit_metadata"] = {
            "run_id": self.audit.run_id,
            "duration_seconds": self.audit.get_duration(),
            "log_file": self.audit.log_path.name
        }


        state.final_report["execution_logs"] = list(
            state.logs
        )

        return True

    # STEP 9 - Build structured governance report

    def build_final_report(self, state):

        compliance_summary = Counter(
            finding["status"]
            for finding in state.compliance_findings
        )

        state.final_report = {

            "report_title": (
                "Responsible AI Governance "
                "and Compliance Assessment"
            ),

            "generated_at": datetime.now(
                timezone.utc
            ).isoformat(),

            "project_id": state.project_data.get(
                "project_id"
            ),

            "project_name": state.project_data.get(
                "project_name"
            ),

            "framework": "SDAIA AI Ethics Principles",

            "assessment_scope": (
                "Selected Plan and Design controls"
            ),

            "workflow_status": state.status,

            "project_analysis": state.project_analysis,

            "risk_assessment": state.risk_assessment,

            "compliance_summary": dict(
                compliance_summary
            ),

            "total_controls": len(
                state.compliance_findings
            ),

            "compliance_findings": (
                state.compliance_findings
            ),

            "reviewer_feedback": (
                state.reviewer_feedback
            ),

            "reflection_iterations": (
                state.reflection_count
            ),

            "review_history": self.review_history,

            "assessment_quality_accepted": (
                state.reviewer_feedback[
                    "review_decision"
                ] == "ACCEPT"
            ),

            "human_review_required": True,

            "deployment_authorized": False,

            "disclaimer": (
                "This report is a preliminary AI-assisted "
                "assessment. It does not constitute official "
                "regulatory certification, legal advice, "
                "or deployment authorization."
            )
        }
