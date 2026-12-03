# ============================================================
# KNOWLEDGE BASE VALIDATION
# Agentic AI Governance & Compliance System
# ============================================================

import json
from pathlib import Path


# STEP 1 - Define project paths

BASE_DIR = Path(__file__).resolve().parent.parent
KB_DIR = BASE_DIR / "knowledge_base"


# STEP 2 - Load JSON files

def load_json(filename):
    file_path = KB_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


# STEP 3 - Check for duplicate IDs

def check_unique_ids(items, label):
    ids = [item["id"] for item in items]

    if len(ids) != len(set(ids)):
        raise ValueError(f"Duplicate IDs found in {label}.")

    print(f"[PASS] Unique IDs in {label}.")


# STEP 4 - Validate the knowledge base

def validate_knowledge_base():

    ethics_data = load_json("ethics_principles.json")
    risk_data = load_json("risk_categories.json")
    controls_data = load_json("assessment_controls.json")

    print("[PASS] All JSON files loaded successfully.")

    principles = ethics_data["principles"]
    risks = risk_data["risk_categories"]
    controls = controls_data["controls"]

    # Validate expected counts
    if len(principles) != 7:
        raise ValueError("Expected 7 ethics principles.")

    if len(risks) != 4:
        raise ValueError("Expected 4 risk categories.")

    if len(controls) != 14:
        raise ValueError("Expected 14 assessment controls.")

    print(f"[PASS] Ethics principles: {len(principles)}")
    print(f"[PASS] Risk categories: {len(risks)}")
    print(f"[PASS] Assessment controls: {len(controls)}")

    # Validate unique IDs
    check_unique_ids(principles, "ethics principles")
    check_unique_ids(risks, "risk categories")
    check_unique_ids(controls, "assessment controls")

    # Validate relationships
    principle_ids = {item["id"] for item in principles}

    for control in controls:
        if control["principle_id"] not in principle_ids:
            raise ValueError(
                f"Invalid principle ID in control {control['id']}."
            )

    print("[PASS] All controls reference valid principles.")

    # Validate source documents
    for data in [ethics_data, risk_data, controls_data]:
        source_file = BASE_DIR / data["framework"]["source_file"]

        if not source_file.is_file():
            raise FileNotFoundError(
                f"Reference file not found: {source_file}"
            )

    print("[PASS] SDAIA reference document exists.")

    print("\nKnowledge Base Validation: SUCCESS")


# STEP 5 - Handle validation errors

def main():
    try:
        validate_knowledge_base()

    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"\n[FAIL] {error}")
        print("Knowledge Base Validation: FAILED")
        return 1

    return 0


# STEP 6 - Execute validation

if __name__ == "__main__":
    raise SystemExit(main())
