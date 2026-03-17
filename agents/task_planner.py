from utils.llm import get_llm
from utils.json_utils import parse_json_with_retry


REQUIRED_FIELDS = ["tasks"]

SCHEMA = """
{
  "tasks": [
    {
      "task_id": 1,
      "description": "clear action to perform"
    }
  ]
}
"""


def plan_tasks(clarified_goal: dict):
    llm = get_llm()

    prompt = f"""
You are an expert project planner.

Create a small, realistic execution plan for the following project.

Project:
{clarified_goal}

Rules:
- Maximum of 6 tasks
- Tasks must be high-impact steps
- Tasks must be executable by an AI system
- Tasks must be ordered logically
- Do not include unnecessary steps

Return ONLY valid JSON with this structure:

{SCHEMA}
"""

    data = parse_json_with_retry(
        llm=llm,
        prompt=prompt,
        required_fields=REQUIRED_FIELDS
    )

    tasks = []

    for task in data["tasks"]:
        tasks.append({
            "task_id": task["task_id"],
            "description": task["description"],
            "status": "pending",
            "result": None
        })

    return tasks
