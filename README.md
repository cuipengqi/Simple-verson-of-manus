# Simple Version of Manus

Manus AI 风格的全栈 Agent 项目：Vue 3 前端 + FastAPI 后端，包含 Planner / Executor / Verify 多智能体编排。

## 项目结构

```
├── frontend/          # Vue 3 + Vite 前端
├── backend/           # FastAPI 后端
│   ├── prompts/       # 各智能体提示词
│   ├── tools/         # 工具注册与实现
│   └── config.example.yaml
```

## 快速开始

### 后端

```bash
cd backend
cp config.example.yaml config.yaml   # 填入 DeepSeek / Tavily API Key
pip install -r requirements.txt
python3 -m uvicorn main:app --reload --port 8000
```

### 前端

```bash
cd frontend
npm install
npm run dev
```

浏览器访问 http://localhost:5173

## 智能体流程

用户消息 → **Planner**（任务拆分）→ **Executor**（工具调用）→ 汇总答案 → **Verify**（校验优化）→ 前端展示

## 配置说明

复制 `backend/config.example.yaml` 为 `config.yaml`，填入：

- `deepseek.api_key` — DeepSeek API Key
- `tavily.api_key` — Tavily 搜索 API Key（可选，使用搜索工具时需要）
