import httpx

from config import load_config


async def web_search(query: str) -> dict:
    """通过 Tavily API 执行联网搜索。"""
    config = load_config()
    tavily = config.get("tavily", {})
    api_key = tavily.get("api_key", "").strip()

    if not api_key or api_key == "tvly-your-api-key":
        raise ValueError("请在 config.yaml 中配置有效的 tavily.api_key")

    async with httpx.AsyncClient(timeout=60.0) as client:
        response = await client.post(
            "https://api.tavily.com/search",
            json={
                "api_key": api_key,
                "query": query,
                "search_depth": "basic",
                "max_results": 5,
            },
        )
        response.raise_for_status()
        return response.json()
