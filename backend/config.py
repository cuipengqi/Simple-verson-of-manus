from pathlib import Path

import yaml

CONFIG_PATH = Path(__file__).parent / "config.yaml"


def load_config() -> dict:
    if not CONFIG_PATH.exists():
        raise FileNotFoundError(
            f"配置文件不存在: {CONFIG_PATH}\n"
            "请复制 config.example.yaml 为 config.yaml 并填入 DeepSeek API Key"
        )

    with CONFIG_PATH.open(encoding="utf-8") as file:
        config = yaml.safe_load(file)

    deepseek = config.get("deepseek", {})
    api_key = deepseek.get("api_key", "").strip()

    if not api_key or api_key == "your-deepseek-api-key":
        raise ValueError("请在 config.yaml 中配置有效的 deepseek.api_key")

    return config
