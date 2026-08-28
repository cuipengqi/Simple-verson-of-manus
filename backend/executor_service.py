import json

from deepseek_service import chat_completion
from prompts.executor import EXECUTOR_SYSTEM_PROMPT, build_executor_user_prompt
from tools.registry import get_tool_definitions, get_tool_handler
from utils import parse_json_response


async def execute_subtask(
    user_query: str,
    plan_goal: str,
    subtask: dict,
) -> dict:
    tool_definitions = get_tool_definitions()
    messages = [
        {"role": "system", "content": EXECUTOR_SYSTEM_PROMPT},
        {
            "role": "user",
            "content": build_executor_user_prompt(
                user_query, plan_goal, subtask, tool_definitions
            ),
        },
    ]

    result = await chat_completion(messages)
    decision = parse_json_response(result["content"])

    output = {
        "subtask_id": subtask.get("id"),
        "subtask_title": subtask.get("title"),
        "decision": decision,
        "tool_result": None,
        "error": None,
    }

    tool_name = decision.get("tool")
    if not tool_name:
        return output

    handler = get_tool_handler(tool_name)
    if not handler:
        output["error"] = f"未知工具: {tool_name}"
        return output

    parameters = decision.get("parameters") or {}
    try:
        tool_result = await handler(**parameters)
        output["tool_result"] = tool_result
    except Exception as exc:
        output["error"] = str(exc)

    return output


async def execute_plan(user_query: str, plan: dict) -> list[dict]:
    plan_goal = plan.get("goal", "")
    subtasks = plan.get("subtasks", [])
    results = []

    for subtask in subtasks:
        result = await execute_subtask(user_query, plan_goal, subtask)
        results.append(result)

    return results
