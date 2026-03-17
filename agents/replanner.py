from utils.llm import get_llm
from utils.json_utils import parse_json_with_retry


REQUIRED_FIELDS = ["action", "tasks"]

SCHEMA = """
{
  "action": "keep_plan | modify_plan",
  "tasks": [
    {
      "task_id": 0,
      "description": "new or updated task"
    }
  ]
}
"""


def replan_tasks(state: dict):
    llm = get_llm()

    remaining_tasks = state["task_queue"]
    completed_tasks = state["completed_tasks"]
    reflection = state["reflection"]

    prompt = f"""
You are a strategic AI project manager.

Goal:
{state["clarified_goal"]}

Completed tasks:
{completed_tasks}

Remaining tasks:
{remaining_tasks}

Latest reflection:
{reflection}

Decide if the plan should change.

Rules:
- Only modify if necessary
- Maximum 2 new tasks
- Keep the plan concise
- Do not recreate completed tasks

Return JSON with this structure:

{SCHEMA}
"""

    data = parse_json_with_retry(
        llm=llm,
        prompt=prompt,
        required_fields=REQUIRED_FIELDS,
        max_retries=3
    )

    return data
