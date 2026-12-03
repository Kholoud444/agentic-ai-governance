# ============================================================
# AUDIT LOGGER TEST
# Agentic AI Governance & Compliance System
# ============================================================

import json

from core.audit_logger import AuditLogger


def main():

    print("=" * 60)
    print("AUDIT LOGGER TESTING")
    print("=" * 60)

    # STEP 1 - Create audit session

    logger = AuditLogger("TEST-001")

    logger.log(
        "WORKFLOW_STARTED",
        "Test workflow started."
    )

    logger.log(
        "AGENT_STARTED",
        "Project Assessment Agent"
    )

    logger.log(
        "AGENT_COMPLETED",
        "Project Assessment Agent"
    )

    logger.log(
        "SECURITY_WARNING",
        "Test security warning.",
        level="WARNING"
    )

    logger.log(
        "SECRET_TEST",
        "Fake API key: gsk_TEST_SECRET_123"
    )

    logger.log(
        "WORKFLOW_COMPLETED",
        "Test workflow completed."
    )

    # STEP 2 - Verify log file creation

    assert logger.log_path.exists()

    print("[PASS] Audit log file created.")

    # STEP 3 - Read recorded events

    with open(
        logger.log_path,
        encoding="utf-8"
    ) as file:

        records = [
            json.loads(line)
            for line in file
        ]

    assert len(records) == 6

    print("[PASS] All 6 events recorded.")

    # STEP 4 - Verify execution ID

    assert all(
        record["run_id"] == logger.run_id
        for record in records
    )

    print("[PASS] Consistent execution ID.")

    # STEP 5 - Verify timestamps

    assert all(
        record.get("timestamp")
        for record in records
    )

    print("[PASS] Timestamps recorded.")

    # STEP 6 - Verify security warning

    assert records[3]["level"] == "WARNING"

    print("[PASS] Security warning recorded.")

    # STEP 7 - Verify API key protection

    assert "gsk_TEST_SECRET_123" not in (
        logger.log_path.read_text(
            encoding="utf-8"
        )
    )

    assert "[REDACTED_API_KEY]" in (
        records[4]["message"]
    )

    print("[PASS] API key redacted.")

    # STEP 8 - Verify execution duration

    assert logger.get_duration() >= 0

    print("[PASS] Execution duration recorded.")

    # STEP 9 - Final results

    print("\n" + "=" * 60)

    print("Total Tests: 7")
    print("Passed: 7")
    print("Failed: 0")
    print("LLM API Calls: 0")

    print("\nRun ID:", logger.run_id)
    print("Log File:", logger.log_path.name)
    print("Duration:", logger.get_duration(), "seconds")

    print("\nAudit Logger Test: SUCCESS")

    print("=" * 60)


if __name__ == "__main__":
    main()
