from deepseek_service import chat_completion
from prompts.verify import VERIFY_SYSTEM_PROMPT, build_verify_user_prompt
from utils import parse_json_response


async def verify_answer(
    user_query: str,
    draft_answer: str,
    plan: dict,
    execution_results: list[dict],
) -> dict:
    messages = [
        {"role": "system", "content": VERIFY_SYSTEM_PROMPT},
        {
            "role": "user",
            "content": build_verify_user_prompt(
                user_query, draft_answer, plan, execution_results
            ),
        },
    ]

    result = await chat_completion(messages)
    verified = parse_json_response(result["content"])

    if "verified_answer" not in verified:
        raise ValueError(f"Verify 返回缺少 verified_answer 字段: {verified}")

    return verified
