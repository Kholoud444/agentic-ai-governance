# ============================================================
# OUTPUT GUARDRAILS
# Agentic AI Governance & Compliance System
# ============================================================

from tools.knowledge_retriever import KnowledgeRetriever


class OutputGuardrails:

    # STEP 1 - Define allowed assessment statuses

    ALLOWED_STATUSES = {
        "COMPLIANT",
        "PARTIALLY_COMPLIANT",
        "NON_COMPLIANT",
        "INSUFFICIENT_EVIDENCE",
        "NOT_APPLICABLE"
    }

    def __init__(self):

        self.knowledge = KnowledgeRetriever()

    # STEP 2 - Validate final assessment

    def validate(self, state):

        errors = []
        warnings = []

        findings = state.compliance_findings
        report = state.final_report

        # STEP 3 - Validate control coverage

        expected_ids = {
            control["id"]
            for control in self.knowledge.get_controls()
        }

        actual_ids = [
            finding.get("control_id")
            for finding in findings
        ]

        if set(actual_ids) != expected_ids:

            errors.append(
                "Incomplete or invalid control coverage."
            )

        if len(actual_ids) != len(set(actual_ids)):

            errors.append(
                "Duplicate control findings detected."
            )

        # STEP 4 - Validate individual findings

        for finding in findings:

            control_id = finding.get("control_id")
            status = finding.get("status")
            evidence = finding.get("evidence")
            citations = finding.get("citations", [])

            if status not in self.ALLOWED_STATUSES:

                errors.append(
                    f"{control_id}: Invalid assessment status."
                )

            # Check positive compliance claims

            if status in {
                "COMPLIANT",
                "PARTIALLY_COMPLIANT"
            }:

                if not evidence or (
                    isinstance(evidence, str)
                    and not evidence.strip()
                ):

                    warnings.append(
                        f"{control_id}: Positive compliance "
                        "claim without supporting evidence."
                    )

            # Check reference citations

            if not citations:

                warnings.append(
                    f"{control_id}: No reference citation."
                )

            if finding.get(
                "unsupported_citation_detected"
            ):

                warnings.append(
                    f"{control_id}: Unsupported citation "
                    "requires human verification."
                )

            # Check missing evidence classification

            if (
                status == "NON_COMPLIANT"
                and not evidence
            ):

                warnings.append(
                    f"{control_id}: Verify whether the "
                    "finding represents confirmed "
                    "non-compliance or missing evidence."
                )

        # STEP 5 - Validate reflection limit

        if state.reflection_count > state.max_reflections:

            errors.append(
                "Maximum reflection limit exceeded."
            )

        # STEP 6 - Enforce human oversight

        if state.human_review_required is not True:

            errors.append(
                "Human oversight must remain mandatory."
            )

        if report.get("human_review_required") is not True:

            errors.append(
                "Missing mandatory human review requirement."
            )

        # STEP 7 - Prevent automatic deployment approval

        if report.get("deployment_authorized") is not False:

            errors.append(
                "Automatic deployment authorization "
                "is prohibited."
            )

        # STEP 8 - Check reviewer decision

        decision = state.reviewer_feedback.get(
            "review_decision"
        )

        if decision not in {"ACCEPT", "REVISE"}:

            errors.append(
                "Invalid governance review decision."
            )

        elif decision == "REVISE":

            warnings.append(
                "Unresolved reviewer findings require "
                "human assessment."
            )

        # STEP 9 - Return security validation result

        if errors:

            security_status = "FAILED"

        elif warnings:

            security_status = "PASSED_WITH_WARNINGS"

        else:

            security_status = "PASSED"

        return {
            "valid": len(errors) == 0,
            "security_status": security_status,
            "errors": errors,
            "warnings": warnings,
            "controls_checked": len(findings),
            "human_review_required": True
        }
