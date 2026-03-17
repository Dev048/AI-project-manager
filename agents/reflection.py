from utils.llm import get_llm
from utils.json_utils import parse_json_with_retry


REQUIRED_FIELDS = [
    "task_effectiveness",
    "goal_progress",
    "should_continue",
    "reason"
]

SCHEMA = """
{
  "task_effectiveness": "low | medium | high",
  "goal_progress": "percentage estimate 0-100",
  "should_continue": true,
  "reason": "brief explanation"
}
"""


def reflect_on_progress(task: dict, execution_result: str, clarified_goal: dict):
    llm = get_llm()

    prompt = f"""
You are a project oversight agent.

Project objective:
{clarified_goal}

Task completed:
{task["description"]}

Execution result:
{execution_result}

Evaluate progress toward the objective.

Return ONLY valid JSON with this structure:

{SCHEMA}

Rules:
- goal_progress must be a realistic percentage
- should_continue should be false only if the goal is essentially complete
- reasoning must reference the task outcome
"""

    data = parse_json_with_retry(
        llm=llm,
        prompt=prompt,
        required_fields=REQUIRED_FIELDS
    )

    data["goal_progress"] = int(data["goal_progress"])
    return data

