import os

import streamlit as st
from dotenv import load_dotenv

from src.crew import run_business_operation

load_dotenv()

st.set_page_config(
    page_title="Autonomous Business Operations",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 Autonomous Business Operations")
st.caption("AI-powered multi-agent business operations assistant")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI Engine", "Gemini")

with col2:
    st.metric("Agent Framework", "CrewAI")

with col3:
    st.metric("Workflow", "3-Agent Sequential")

st.divider()

st.header("Business Operations")

operation = st.selectbox(
    "Select an operation",
    [
        "Business Analysis",
        "Task Planning",
        "Content Generation",
        "Customer Support",
        "Report Generation",
    ],
)

business_request = st.text_area(
    "Describe the business problem or operation",
    placeholder=(
        "Example: Our small e-commerce business receives many customer "
        "support messages every day. Response times are increasing and "
        "customers are complaining about delayed replies."
    ),
    height=180,
)

if st.button("Run Autonomous Operation", type="primary"):
    if not business_request.strip():
        st.warning("Please describe a business problem first.")
    elif not os.getenv("GEMINI_API_KEY"):
        st.error(
            "GEMINI_API_KEY is missing. Create a .env file and add your API key."
        )
    else:
        request = (
            f"Requested operation: {operation}\n\n"
            f"Business request:\n{business_request}"
        )

        with st.spinner(
            "AI agents are analyzing the problem and preparing the operation plan..."
        ):
            try:
                result = run_business_operation(request)

                st.success("Operation completed successfully.")

                st.subheader("Executive Report")

                if hasattr(result, "raw"):
                    st.markdown(result.raw)
                else:
                    st.markdown(str(result))

            except Exception as exc:
                st.error("The operation could not be completed.")
                st.exception(exc)

st.divider()

st.caption(
    "Autonomous Business Operations • CrewAI + Google Gemini"
)