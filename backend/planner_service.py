import json

from deepseek_service import chat_completion
from prompts.planner import PLANNER_SYSTEM_PROMPT, build_planner_user_prompt
from tools.registry import get_tool_definitions
from utils import parse_json_response


async def plan_user_query(user_query: str) -> dict:
    tool_definitions = get_tool_definitions()
    messages = [
        {"role": "system", "content": PLANNER_SYSTEM_PROMPT},
        {
            "role": "user",
            "content": build_planner_user_prompt(user_query, tool_definitions),
        },
    ]

    result = await chat_completion(messages)
    content = result["content"]

    try:
        plan = parse_json_response(content)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Planner 返回内容无法解析为 JSON: {content}") from exc

    if "subtasks" not in plan:
        raise ValueError(f"Planner 返回缺少 subtasks 字段: {plan}")

    return plan
