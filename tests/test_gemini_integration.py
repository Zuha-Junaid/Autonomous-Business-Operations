import os

import pytest
from dotenv import load_dotenv
from crewai import LLM

load_dotenv()


@pytest.mark.integration
def test_gemini_crewai_integration():
    api_key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("GEMINI_MODEL")

    if not api_key:
        pytest.skip("GEMINI_API_KEY is not configured.")

    if not model:
        pytest.skip("GEMINI_MODEL is not configured.")

    llm = LLM(
        model=model,
        api_key=api_key,
        temperature=0,
    )

    response = llm.call(
        "Reply with exactly: Gemini and CrewAI integration is working."
    )

    assert response is not None
    assert "Gemini" in str(response)
