import json

from deepseek_service import chat_completion
from executor_service import execute_subtask
from planner_service import plan_user_query
from verify_service import verify_answer


def build_summary_prompt(
    user_query: str,
    plan: dict,
    execution_results: list[dict],
) -> str:
    context = json.dumps(
        {"plan": plan, "execution_results": execution_results},
        ensure_ascii=False,
        indent=2,
    )
    return (
        f"用户问题：{user_query}\n\n"
        f"任务规划与执行结果：\n{context}\n\n"
        "请基于以上信息，给用户一个完整、清晰的回答。"
    )


async def generate_final_answer(
    user_query: str,
    plan: dict,
    execution_results: list[dict],
) -> str:
    prompt = build_summary_prompt(user_query, plan, execution_results)
    print(f"[汇总答案输入] {prompt}")

    result = await chat_completion([{"role": "user", "content": prompt}])
    return result["content"]


async def run_agent_pipeline(user_query: str):
    """生成 SSE 事件流：plan → todo_start → todo_done → message → done"""
    try:
        yield {"type": "planning"}

        plan = await plan_user_query(user_query)
        yield {"type": "plan", "data": plan}

        execution_results = []
        for subtask in plan.get("subtasks", []):
            subtask_id = subtask.get("id")
            yield {"type": "todo_start", "id": subtask_id}

            result = await execute_subtask(
                user_query,
                plan.get("goal", ""),
                subtask,
            )
            execution_results.append(result)
            yield {"type": "todo_done", "id": subtask_id, "data": result}

        draft_answer = await generate_final_answer(user_query, plan, execution_results)

        verified = await verify_answer(
            user_query, draft_answer, plan, execution_results
        )
        print(f"[Verify 输出] {json.dumps(verified, ensure_ascii=False)}")

        yield {"type": "message", "content": verified["verified_answer"]}
        yield {"type": "done"}
    except Exception as exc:
        print(f"[调用失败] {exc}")
        yield {"type": "error", "message": str(exc)}
