import os

from dotenv import load_dotenv
from crewai import Agent, Crew, LLM, Process, Task

load_dotenv()


MODEL = os.getenv("GEMINI_MODEL", "gemini/gemini-3.6-flash")
API_KEY = os.getenv("GEMINI_API_KEY")


def create_llm() -> LLM:
    if not API_KEY:
        raise RuntimeError(
            "GEMINI_API_KEY is not configured. "
            "Create a .env file and add GEMINI_API_KEY=your_key."
        )

    return LLM(
        model=MODEL,
        api_key=API_KEY,
        temperature=1.0,
    )


def create_business_crew() -> Crew:
    llm = create_llm()

    analyst = Agent(
        role="Business Operations Analyst",
        goal=(
            "Analyze the user's business problem, identify its root causes, "
            "constraints, opportunities, risks, and measurable objectives."
        ),
        backstory=(
            "You are a senior business operations analyst with experience "
            "in process optimization, operational efficiency, and strategic "
            "decision-making."
        ),
        llm=llm,
        allow_delegation=False,
        verbose=False,
    )

    planner = Agent(
        role="Operations Strategy Planner",
        goal=(
            "Transform the business analysis into a practical, prioritized "
            "and measurable execution plan."
        ),
        backstory=(
            "You are an experienced operations strategist who converts "
            "business problems into structured workflows, priorities, "
            "responsibilities, KPIs, and implementation steps."
        ),
        llm=llm,
        allow_delegation=False,
        verbose=False,
    )

    reporter = Agent(
        role="Executive Business Reporter",
        goal=(
            "Produce a concise executive-ready report containing the "
            "analysis, recommended actions, priorities, KPIs, risks, "
            "and expected outcomes."
        ),
        backstory=(
            "You are a senior executive communications specialist. "
            "You turn complex operational analysis into clear reports "
            "that decision-makers can immediately act upon."
        ),
        llm=llm,
        allow_delegation=False,
        verbose=False,
    )

    analysis_task = Task(
        description=(
            "Analyze the following business request:\n\n"
            "{business_request}\n\n"
            "Identify:\n"
            "1. The core business problem\n"
            "2. Root causes\n"
            "3. Operational impact\n"
            "4. Key constraints\n"
            "5. Opportunities\n"
            "6. Risks\n"
            "7. Success criteria"
        ),
        expected_output=(
            "A structured business analysis containing the problem, "
            "root causes, impacts, constraints, opportunities, risks, "
            "and measurable success criteria."
        ),
        agent=analyst,
    )

    planning_task = Task(
        description=(
            "Using the business analysis produced by the previous agent, "
            "create an actionable operations plan.\n\n"
            "The original request is:\n{business_request}\n\n"
            "Include:\n"
            "1. Immediate actions\n"
            "2. Short-term actions\n"
            "3. Long-term actions\n"
            "4. Priorities\n"
            "5. KPIs\n"
            "6. Dependencies\n"
            "7. Risks and mitigations"
        ),
        expected_output=(
            "A prioritized operational execution plan with clear actions, "
            "KPIs, dependencies, risks, and mitigation strategies."
        ),
        agent=planner,
        context=[analysis_task],
    )

    reporting_task = Task(
        description=(
            "Create the final executive report using the business analysis "
            "and operations plan.\n\n"
            "The report must contain:\n"
            "- Executive Summary\n"
            "- Problem Definition\n"
            "- Key Findings\n"
            "- Recommended Strategy\n"
            "- Action Plan\n"
            "- KPIs\n"
            "- Risks and Mitigations\n"
            "- Expected Business Outcomes\n\n"
            "Use concise professional language."
        ),
        expected_output=(
            "A polished executive-ready business operations report."
        ),
        agent=reporter,
        context=[analysis_task, planning_task],
    )

    return Crew(
        agents=[analyst, planner, reporter],
        tasks=[analysis_task, planning_task, reporting_task],
        process=Process.sequential,
        verbose=False,
    )


def run_business_operation(business_request: str):
    crew = create_business_crew()

    return crew.kickoff(
        inputs={
            "business_request": business_request,
        }
    )