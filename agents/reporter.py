from utils.llm import get_llm
from utils.json_utils import parse_json_with_retry


REQUIRED_FIELDS = ["summary"]

SCHEMA = """
{
  "summary": "concise project completion summary"
}
"""


def generate_final_report(state: dict):
    llm = get_llm()

    prompt = f"""
You are a senior project reviewer.

A project has finished execution.

Project objective:
{state["clarified_goal"]}

Completed tasks:
{state["completed_tasks"]}

Final reflection:
{state["reflection"]}

Write a concise project summary describing:

- what was accomplished
- whether the objective was achieved
- overall system effectiveness

Return ONLY valid JSON with this structure:

{SCHEMA}
"""

    data = parse_json_with_retry(
        llm=llm,
        prompt=prompt,
        required_fields=REQUIRED_FIELDS
    )

    return data["summary"]
