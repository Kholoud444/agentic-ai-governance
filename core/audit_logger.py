# ============================================================
# AUDIT LOGGER
# Agentic AI Governance & Compliance System
# ============================================================

import json
import re
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4
from time import perf_counter


BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"


class AuditLogger:

    # STEP 1 - Initialize audit session

    def __init__(self, project_id):

        self.run_id = uuid4().hex
        self.project_id = project_id
        self.started_at = perf_counter()

        LOG_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        self.log_path = (
            LOG_DIR / f"audit_{self.run_id}.jsonl"
        )

    # STEP 2 - Redact common API key patterns

    @staticmethod
    def sanitize(message):

        message = str(message)

        message = re.sub(
            r"gsk_[A-Za-z0-9_-]+",
            "[REDACTED_API_KEY]",
            message
        )

        message = re.sub(
            r"(?i)Bearer\s+\S+",
            "Bearer [REDACTED]",
            message
        )

        return message

    # STEP 3 - Record an audit event

    def log(self, event, message, level="INFO"):

        record = {
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat(),

            "run_id": self.run_id,

            "project_id": self.sanitize(
                self.project_id
            ),

            "level": level,

            "event": event,

            "message": self.sanitize(message),

            "elapsed_seconds": round(
                perf_counter() - self.started_at,
                3
            )
        }

        with open(
            self.log_path,
            "a",
            encoding="utf-8"
        ) as file:

            file.write(
                json.dumps(
                    record,
                    ensure_ascii=False
                ) + "\n"
            )

        return record

    # STEP 4 - Calculate total execution time

    def get_duration(self):

        return round(
            perf_counter() - self.started_at,
            3
        )
