import json


class JSONValidationError(Exception):
    pass


def validate_required_fields(data: dict, required_fields: list):
    missing = [field for field in required_fields if field not in data]

    if missing:
        raise JSONValidationError(f"Missing required fields: {missing}")


def parse_json_with_retry(llm, prompt: str, required_fields: list, max_retries: int = 2):
    """
    Ensures LLM returns valid JSON and required fields.
    Retries with correction prompt if validation fails.
    """

    current_prompt = prompt

    for attempt in range(max_retries + 1):

        response = llm.invoke(current_prompt)
        raw_output = (response.content or "").strip()
        start = raw_output.find("{")
        end = raw_output.rfind("}")

        if start != -1 and end != -1:
            raw_output = raw_output[start:end+1]


        try:
            data = json.loads(raw_output)

            validate_required_fields(data, required_fields)

            return data

        except Exception as e:

            if attempt == max_retries:
                raise e

            current_prompt = f"""
Your previous output was invalid.

Error:
{str(e)}

Previous output:
{raw_output}

Return ONLY valid JSON following the schema exactly.
"""
