from tools.search import web_search

# 模型可调用的工具列表维护在此文件
TOOLS = [
    {
        "name": "web_search",
        "description": "使用 Tavily 搜索引擎在互联网上检索最新信息，适用于事实查询、新闻、资料调研等场景。",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "搜索关键词或自然语言问题",
                },
            },
            "required": ["query"],
        },
        "handler": web_search,
    },
]


def get_tool_definitions() -> list[dict]:
    """返回供 Planner / 模型使用的工具定义（不含 handler）。"""
    return [{key: value for key, value in tool.items() if key != "handler"} for tool in TOOLS]


def get_tool_handler(name: str):
    for tool in TOOLS:
        if tool["name"] == name:
            return tool["handler"]
    return None
