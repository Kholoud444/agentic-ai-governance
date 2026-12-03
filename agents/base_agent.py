# ============================================================
# BASE AGENT
# Agentic AI Governance & Compliance System
# ============================================================

import json
from abc import ABC, abstractmethod

from core.llm_client import call_llm
from core.state import GovernanceState


class BaseAgent(ABC):

    def __init__(self, name):
        self.name = name

    # STEP 1 - Communicate with the LLM

    def generate(self, system_prompt, data):

        user_prompt = json.dumps(
            data,
            ensure_ascii=False,
            indent=2
        )

        response = call_llm(
            system_prompt,
            user_prompt
        ).strip()

        # Remove optional Markdown formatting

        if response.startswith("```"):

            lines = response.splitlines()

            if lines[-1].strip() == "```":
                response = "\n".join(lines[1:-1])

        # Parse structured response

        result = json.loads(response)

        if not isinstance(result, dict):
            raise ValueError("Expected a JSON object.")

        return result

    # STEP 2 - Execute agent and record logs

    def run(self, state):

        state.add_log(f"{self.name}: Started.")

        try:

            self.process(state)

            state.add_log(
                f"{self.name}: Completed successfully."
            )

            return True

        except Exception as error:
            print("API Status Code:", getattr(error, "status_code", "N/A"))
            print("Error Details:", str(error))

            state.add_error(
                f"{self.name}: {type(error).__name__}"
            )

            state.add_log(f"{self.name}: Failed.")

            state.status = "FAILED"

            return False

    # STEP 3 - Define the specialized agent task

    @abstractmethod
    def process(self, state: GovernanceState):
        pass
