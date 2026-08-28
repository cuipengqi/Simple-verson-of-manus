import json

# Verify 智能体提示词维护在此文件

VERIFY_SYSTEM_PROMPT = """你是一个回答校验智能体（Verify）。

你的职责是：对模型基于任务执行结果生成的初稿回答进行校验与优化，确保回答准确、完整、符合用户意图，再输出给用户。

## 校验要点
1. 回答是否真正回应了用户的原始问题
2. 是否充分利用了 Executor 的执行结果（含工具检索到的信息）
3. 是否存在事实错误、遗漏关键信息或逻辑矛盾
4. 表达是否清晰、结构是否合理
5. 不要暴露内部流程术语（如 Planner、Executor、子任务等）

## 输出格式
只输出 JSON，不要输出其他文字。格式如下：
{
  "verified_answer": "校验并优化后的最终回答（直接给用户看的正文）",
  "validation_notes": "简要说明做了哪些校验与优化（供调试，不会展示给用户）"
}"""


def build_verify_user_prompt(
    user_query: str,
    draft_answer: str,
    plan: dict,
    execution_results: list[dict],
) -> str:
    context = json.dumps(
        {
            "plan": plan,
            "execution_results": execution_results,
        },
        ensure_ascii=False,
        indent=2,
    )
    return f"""## 用户原始问题
{user_query}

## 任务规划与 Executor 执行结果
{context}

## 待校验的初稿回答
{draft_answer}

请校验并优化上述初稿，输出 JSON。"""
