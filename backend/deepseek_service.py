import json
import re

import httpx

from config import load_config


async def chat_completion(messages: list[dict], model: str | None = None) -> dict[str, str | None]:
    config = load_config()
    deepseek = config["deepseek"]

    api_key = deepseek["api_key"]
    base_url = deepseek.get("base_url", "https://api.deepseek.com").rstrip("/")
    model_name = model or deepseek.get("model", "deepseek-reasoner")

    async with httpx.AsyncClient(timeout=120.0) as client:
        response = await client.post(
            f"{base_url}/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": model_name,
                "messages": messages,
            },
        )
        response.raise_for_status()
        data = response.json()

    message = data["choices"][0]["message"]
    return {
        "content": message.get("content") or "",
        "reasoning_content": message.get("reasoning_content"),
    }


async def chat_with_reasoner(user_message: str) -> dict[str, str | None]:
    return await chat_completion([{"role": "user", "content": user_message}])
