# ============================================================
# HUMAN REVIEW TEST
# Agentic AI Governance & Compliance System
# ============================================================

import json
from copy import deepcopy
from pathlib import Path

from core.human_review import HumanReview
from core.audit_logger import AuditLogger


BASE_DIR = Path(__file__).resolve().parent.parent


def main():

    print("=" * 60)
    print("HUMAN-IN-THE-LOOP TESTING")
    print("=" * 60)

    # STEP 1 - Load existing governance report

    with open(
        BASE_DIR / "reports" / "governance_workflow_test.json",
        encoding="utf-8"
    ) as file:
        report = json.load(file)

    original_report = deepcopy(report)

    reviewer = HumanReview()
    logger = AuditLogger("HITL-TEST-001")

    # STEP 2 - Test human approval

    approved = reviewer.review(
        report,
        "Test Reviewer",
        "APPROVED",
        "Assessment report reviewed.",
        logger
    )

    assert approved["human_review_status"] == "HUMAN_APPROVED"

    print("[PASS] Human approval recorded.")

    # STEP 3 - Test human rejection

    rejected = reviewer.review(
        report,
        "Test Reviewer",
        "REJECTED",
        "Unresolved governance risks.",
        logger
    )

    assert rejected["human_review_status"] == "HUMAN_REJECTED"

    print("[PASS] Human rejection recorded.")

    # STEP 4 - Test request for changes

    revised = reviewer.review(
        report,
        "Test Reviewer",
        "REQUEST_CHANGES",
        "Additional evidence is required.",
        logger
    )

    assert revised["human_review_status"] == "HUMAN_CHANGES_REQUESTED"

    print("[PASS] Change request recorded.")

    # STEP 5 - Prevent unauthorized deployment

    assert all(
        result["deployment_authorized"] is False
        for result in [approved, rejected, revised]
    )

    print("[PASS] Automatic deployment prevented.")

    # STEP 6 - Reject invalid decisions

    try:
        reviewer.review(
            report,
            "Test Reviewer",
            "DEPLOY",
            "Invalid decision.",
            logger
        )
    except ValueError:
        print("[PASS] Invalid decision rejected.")
    else:
        raise AssertionError("Invalid decision accepted.")

    # STEP 7 - Require human justification

    try:
        reviewer.review(
            report,
            "Test Reviewer",
            "APPROVED",
            "",
            logger
        )
    except ValueError:
        print("[PASS] Missing justification rejected.")
    else:
        raise AssertionError("Missing justification accepted.")

    # STEP 8 - Preserve original AI report

    assert report == original_report

    print("[PASS] Original AI report preserved.")

    # STEP 9 - Verify audit records

    with open(logger.log_path, encoding="utf-8") as file:
        records = [json.loads(line) for line in file]

    review_events = [
        record for record in records
        if record["event"] == "HUMAN_REVIEW_COMPLETED"
    ]

    assert len(review_events) == 3

    print("[PASS] Human decisions recorded in audit trail.")

    # STEP 10 - Save reviewed report

    report_path = (
        BASE_DIR / "reports" / "human_review_test.json"
    )

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(revised, file, indent=4, ensure_ascii=False)

    with open(report_path, encoding="utf-8") as file:
        saved_report = json.load(file)

    assert saved_report == revised

    print("[PASS] Reviewed report saved.")

    # STEP 11 - Final results

    print("\n" + "=" * 60)
    print("Total Tests: 9")
    print("Passed: 9")
    print("Failed: 0")
    print("LLM API Calls: 0")

    print("\nReport:", report_path.name)
    print("Audit File:", logger.log_path.name)

    print("\nHuman Review Test: SUCCESS")
    print("=" * 60)


if __name__ == "__main__":
    main()
