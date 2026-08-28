import json
import re


def parse_json_response(content: str) -> dict:
    text = content.strip()

    code_block = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if code_block:
        text = code_block.group(1).strip()

    return json.loads(text)
