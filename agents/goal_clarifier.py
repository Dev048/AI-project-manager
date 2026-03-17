from utils.llm import get_llm
from utils.json_utils import parse_json_with_retry

REQUIRED_FIELDS = [
    "objective",
    "success_criteria",
    "constraints",
    "scope"
]

SCHEMA = """
{
  "objective": "restated clear goal",
  "success_criteria": ["list of measurable outcomes"],
  "constraints": ["important limitations"],
  "scope": "what is included in the project"
}
"""


def clarify_goal(goal: str):
    llm = get_llm()

    prompt = f"""
You are a project planning specialist.

Transform the following vague goal into a structured objective.

Goal:
{goal}

Return ONLY valid JSON with this structure:

{SCHEMA}

Rules:
- success_criteria must be measurable
- constraints should mention realistic limits
- scope should clarify boundaries
- no explanations outside JSON
"""

    return parse_json_with_retry(
        llm=llm,
        prompt=prompt,
        required_fields=REQUIRED_FIELDS
    )
