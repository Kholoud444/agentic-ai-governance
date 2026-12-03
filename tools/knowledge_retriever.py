# ============================================================
# KNOWLEDGE RETRIEVAL TOOL
# Agentic AI Governance & Compliance System
# ============================================================

import json
from pathlib import Path


# STEP 1 - Define knowledge base path

BASE_DIR = Path(__file__).resolve().parent.parent
KB_DIR = BASE_DIR / "knowledge_base"


# STEP 2 - Knowledge retrieval class

class KnowledgeRetriever:

    def __init__(self):

        self.principles = self._load_json(
            "ethics_principles.json"
        )["principles"]

        self.risk_categories = self._load_json(
            "risk_categories.json"
        )["risk_categories"]

        self.controls = self._load_json(
            "assessment_controls.json"
        )["controls"]


    def _load_json(self, filename):

        with open(KB_DIR / filename, "r",
                  encoding="utf-8") as file:

            return json.load(file)


    # STEP 3 - Retrieve ethics principles

    def get_principles(self):

        return self.principles


    # STEP 4 - Retrieve risk categories

    def get_risk_categories(self):

        return self.risk_categories


    # STEP 5 - Retrieve assessment controls

    def get_controls(self):

        return self.controls


    # STEP 6 - Filter controls by principle

    def get_controls_by_principle(self, principle_id):

        return [
            control for control in self.controls
            if control["principle_id"] == principle_id
        ]


    # STEP 7 - Retrieve a specific control

    def get_control_by_id(self, control_id):

        for control in self.controls:

            if control["id"] == control_id:
                return control

        return None


# STEP 8 - Test knowledge retrieval

if __name__ == "__main__":

    retriever = KnowledgeRetriever()

    print("Principles:", len(retriever.get_principles()))
    print("Risk Categories:", len(retriever.get_risk_categories()))
    print("Controls:", len(retriever.get_controls()))

    print("\nFairness Controls:")

    for control in retriever.get_controls_by_principle("P1"):
        print(control["id"], "-", control["question"])

    print("\nKnowledge Retrieval: SUCCESS")

