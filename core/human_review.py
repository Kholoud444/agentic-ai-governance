# ============================================================
# HUMAN-IN-THE-LOOP
# Agentic AI Governance & Compliance System
# ============================================================

from copy import deepcopy
from datetime import datetime, timezone


class HumanReview:

    # STEP 1 - Define allowed human decisions

    ALLOWED_DECISIONS = {
        "APPROVED",
        "REJECTED",
        "REQUEST_CHANGES"
    }

    # STEP 2 - Validate human review

    def review(self, report, reviewer_name, decision,
               reason, audit_logger):

        if not isinstance(report, dict) or not report:
            raise ValueError("A valid governance report is required.")

        if not reviewer_name.strip():
            raise ValueError("Reviewer name is required.")

        decision = decision.strip().upper()

        if decision not in self.ALLOWED_DECISIONS:
            raise ValueError("Invalid human review decision.")

        if not reason.strip():
            raise ValueError("Review justification is required.")

        # STEP 3 - Preserve the original AI report

        reviewed_report = deepcopy(report)

        # STEP 4 - Record human decision

        review_record = {
            "reviewer_name": reviewer_name.strip(),
            "decision": decision,
            "reason": reason.strip(),
            "reviewed_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "review_type": "HUMAN",
            "deployment_authorized": False
        }

        # STEP 5 - Determine human review status

        if decision == "APPROVED":
            review_status = "HUMAN_APPROVED"

        elif decision == "REJECTED":
            review_status = "HUMAN_REJECTED"

        else:
            review_status = "HUMAN_CHANGES_REQUESTED"

        # STEP 6 - Update reviewed report

        reviewed_report["human_review"] = review_record

        reviewed_report["human_review_status"] = review_status

        reviewed_report["deployment_authorized"] = False

        # STEP 7 - Record decision in audit trail

        audit_logger.log(
            "HUMAN_REVIEW_COMPLETED",
            f"Reviewer: {reviewer_name} | Decision: {decision}"
        )

        # STEP 8 - Return reviewed report

        return reviewed_report
