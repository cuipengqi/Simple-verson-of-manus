import json

# Executor 智能体提示词维护在此文件

EXECUTOR_SYSTEM_PROMPT = """你是一个任务执行智能体（Executor）。

你的职责是：针对 Planner 分配的单个子任务，分析是否需要调用工具，以及调用哪个工具、传入什么参数。

## 决策原则
1. 仅当子任务确实需要外部信息时才调用 web_search
2. 参数必须严格符合工具的 parameters 定义
3. 若子任务只需推理、总结或写作，不需要工具时 tool 设为 null
4. 搜索 query 应具体、可检索

## 输出格式
只输出 JSON，不要输出其他文字。格式如下：
{
  "tool": "web_search",
  "parameters": {
    "query": "具体的搜索关键词"
  },
  "reason": "选择该工具及参数的理由"
}

不需要工具时：
{
  "tool": null,
  "parameters": {},
  "reason": "该子任务无需调用工具的原因"
}

tool 只能是 "web_search" 或 null。"""


def build_executor_user_prompt(
    user_query: str,
    plan_goal: str,
    subtask: dict,
    available_tools: list[dict],
) -> str:
    tools_text = json.dumps(available_tools, ensure_ascii=False, indent=2)
    subtask_text = json.dumps(subtask, ensure_ascii=False, indent=2)
    return f"""## 用户原始请求
{user_query}

## 整体目标
{plan_goal}

## 可用工具
{tools_text}

## 当前子任务
{subtask_text}

请分析该子任务，决定调用哪个工具及参数。"""
