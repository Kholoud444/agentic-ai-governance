# ============================================================
# LLM CLIENT
# Agentic AI Governance & Compliance System
# ============================================================

import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq


# STEP 1 - Load environment variables

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GROQ_API_KEY")
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")


# STEP 2 - Create the LLM client

def get_client():

    if not API_KEY:
        raise ValueError("GROQ_API_KEY is missing.")

    return Groq(
        api_key=API_KEY,
        timeout=60.0,
        max_retries=2
    )


# STEP 3 - Generate an LLM response

def call_llm(system_prompt, user_prompt):

    client = get_client()

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        temperature=0.2,
        max_completion_tokens=4096
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("Empty response from LLM.")

    return content


# STEP 4 - Test the LLM connection

def test_connection():

    try:
        response = call_llm(
            system_prompt=(
                "You are an AI governance assistant. "
                "Respond in English."
            ),
            user_prompt=(
                "Explain responsible AI governance "
                "in two short sentences."
            )
        )

        print("[PASS] LLM connection successful.")
        print("Provider: Groq")
        print(f"Model: {MODEL}")
        print("\nLLM Response:")
        print(response)

        return True

    except Exception as error:

        print("[FAIL] LLM connection failed.")
        print(f"Error Type: {type(error).__name__}")

        return False


# STEP 5 - Run connection test

if __name__ == "__main__":
    raise SystemExit(0 if test_connection() else 1)