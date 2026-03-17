from utils.llm import get_llm
from utils.json_utils import parse_json_with_retry
from tools.web_search import search_web
from tools.data_analysis import analyze_startup_data


REQUIRED_FIELDS = ["execution_summary"]

SCHEMA = """
{
  "execution_summary": "concise result of performing the task"
}
"""


def execute_task(task: dict, clarified_goal: dict):
    llm = get_llm()

    description = task["description"]

    research_needed = any(word in description.lower() for word in [
        "research",
        "analyze",
        "market",
        "dataset",
        "investigate"
    ])

    research_data = None

    if research_needed:
        research_data = search_web(description)

    analysis_needed = any(word in description.lower() for word in [
    "analyze",
    "metrics",
    "evaluation",
    "performance",
    "data"
])

    analysis_data = None

    if analysis_needed:
        analysis_data = analyze_startup_data(description)


    prompt = f"""
You are an AI execution agent.

Project:
{clarified_goal}

Task:
{description}

External research (if available):
{research_data}

Data analysis:
{analysis_data}

Use the information to produce a realistic execution outcome.

Return ONLY valid JSON with this structure:

{SCHEMA}
"""

    data = parse_json_with_retry(
        llm=llm,
        prompt=prompt,
        required_fields=REQUIRED_FIELDS
    )

    return data["execution_summary"]
