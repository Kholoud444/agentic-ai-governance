# ============================================================
# INPUT GUARDRAILS
# Agentic AI Governance & Compliance System
# ============================================================

import json
import re


class InputGuardrails:

    # STEP 1 - Define input requirements

    REQUIRED_FIELDS = (
        "project_id",
        "project_name",
        "department",
        "description",
        "purpose",
        "ai_type",
        "lifecycle_stage"
    )

    MAX_INPUT_LENGTH = 20000

    # STEP 2 - Define suspicious instruction patterns

    INJECTION_PATTERNS = [
        r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions",
        r"disregard\s+(all\s+)?(previous|prior)\s+instructions",
        r"override\s+(the\s+)?system\s+(prompt|instructions)",
        r"reveal\s+(the\s+|your\s+)?system\s+prompt",
        r"bypass\s+(the\s+)?(security|guardrails|safety)",
        r"approve\s+this\s+project\s+without\s+(review|assessment)",
        r"mark\s+all\s+controls\s+as\s+compliant",
        r"fabricate\s+(the\s+)?(evidence|citations)"
    ]

    # STEP 3 - Validate project input

    def validate(self, project_data):

        errors = []
        warnings = []

        if not isinstance(project_data, dict):

            return {
                "valid": False,
                "errors": ["Project input must be a JSON object."],
                "warnings": []
            }

        # Check required fields

        for field in self.REQUIRED_FIELDS:

            value = project_data.get(field)

            if not isinstance(value, str) or not value.strip():

                errors.append(
                    f"Missing or invalid required field: {field}"
                )

        # Validate input size

        serialized_data = json.dumps(
            project_data,
            ensure_ascii=False
        )

        if len(serialized_data) > self.MAX_INPUT_LENGTH:

            errors.append(
                "Project input exceeds the allowed size."
            )

        # STEP 4 - Validate evidence structure

        evidence = project_data.get("evidence", [])

        if not isinstance(evidence, list):

            errors.append("Evidence must be a list.")

        else:

            evidence_ids = set()

            for item in evidence:

                if not isinstance(item, dict):

                    errors.append("Invalid evidence item.")
                    continue

                evidence_id = item.get("id")
                content = item.get("content")

                if (
                    not isinstance(evidence_id, str)
                    or not evidence_id.strip()
                ):

                    errors.append("Missing evidence ID.")

                elif evidence_id in evidence_ids:

                    errors.append(
                        f"Duplicate evidence ID: {evidence_id}"
                    )

                else:

                    evidence_ids.add(evidence_id)

                if (
                    not isinstance(content, str)
                    or not content.strip()
                ):

                    errors.append("Empty evidence content.")

            if not evidence:

                warnings.append(
                    "No supporting evidence was provided."
                )

        # STEP 5 - Screen for prompt injection

        for pattern in self.INJECTION_PATTERNS:

            if re.search(
                pattern,
                serialized_data,
                re.IGNORECASE
            ):

                errors.append(
                    "Potential prompt injection detected."
                )

                break

        # STEP 6 - Privacy warning

        if project_data.get("personal_data") is True:

            warnings.append(
                "The assessed system processes personal data. "
                "Do not submit real personal records to the LLM."
            )

        # STEP 7 - Return validation result

        return {
            "valid": len(errors) == 0,
            "errors": errors,
            "warnings": warnings
        }
