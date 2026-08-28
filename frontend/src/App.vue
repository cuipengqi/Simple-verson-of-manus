<script setup>
import { ref, computed } from 'vue'
import TaskSidebar from './components/TaskSidebar.vue'
import ChatArea from './components/ChatArea.vue'
import ChatInput from './components/ChatInput.vue'
import OutputPanel from './components/OutputPanel.vue'
import TodoList from './components/TodoList.vue'
import { sendMessage as sendMessageApi } from './api.js'

const tasks = ref([
  {
    id: '1',
    title: '市场调研报告',
    status: 'completed',
    updatedAt: '2 小时前',
    outputs: [
      {
        id: 'f1',
        name: 'market_research.md',
        type: 'markdown',
        content: `# 市场调研报告

## 执行摘要

本报告对 2025 年 AI Agent 市场进行了全面分析，涵盖市场规模、竞争格局与用户需求。

## 市场规模

- 全球 AI Agent 市场规模预计 2025 年达到 **$52 亿**
- 年复合增长率 (CAGR) 约为 **45%**
- 企业级应用占比超过 60%

## 主要竞争者

| 产品 | 定位 | 优势 |
|------|------|------|
| Manus | 通用 Agent | 端到端任务执行 |
| Cursor | 编程 Agent | IDE 深度集成 |
| Devin | 软件工程 | 自主编程能力 |

## 结论

AI Agent 市场正处于爆发期，自主任务执行能力将成为核心竞争力。`,
      },
      {
        id: 'f2',
        name: 'competitor_analysis.csv',
        type: 'csv',
        content: `产品,市场份额,用户评分,定价
Manus,18%,4.5,$20/月
Cursor,25%,4.7,$20/月
Devin,12%,4.2,$500/月
GitHub Copilot,30%,4.3,$10/月
Replit Agent,8%,4.0,$25/月`,
      },
    ],
  },
  {
    id: '2',
    title: '网站原型设计',
    status: 'in_progress',
    updatedAt: '刚刚',
    outputs: [
      {
        id: 'f3',
        name: 'index.html',
        type: 'html',
        content: `<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>产品落地页</title>
  <style>
    body { font-family: system-ui; max-width: 800px; margin: 0 auto; padding: 2rem; }
    h1 { color: #1a1a1a; }
    .cta { background: #2563eb; color: white; padding: 12px 24px; border-radius: 8px; }
  </style>
</head>
<body>
  <h1>欢迎使用 AI Agent 平台</h1>
  <p>让 AI 帮你完成复杂任务，从调研到交付一站搞定。</p>
  <button class="cta">立即开始</button>
</body>
</html>`,
      },
    ],
  },
  {
    id: '3',
    title: '数据分析脚本',
    status: 'pending',
    updatedAt: '昨天',
    outputs: [],
  },
])

const activeTaskId = ref('1')
const messages = ref([
  {
    id: 'm1',
    role: 'assistant',
    content: '你好！我是 Manus，你的 AI 助手。我可以帮你完成市场调研、网站开发、数据分析等复杂任务。请告诉我你想做什么？',
    timestamp: new Date(Date.now() - 3600000),
  },
])

const panelOpen = ref(false)
const selectedFile = ref(null)
const isPlanning = ref(false)
const todos = ref([])
const planGoal = ref('')

const activeTask = computed(() =>
  tasks.value.find((t) => t.id === activeTaskId.value)
)

function selectTask(taskId) {
  activeTaskId.value = taskId
  panelOpen.value = false
  selectedFile.value = null
}

async function sendMessage(text) {
  if (!text.trim()) return

  const trimmed = text.trim()

  messages.value.push({
    id: `m${Date.now()}`,
    role: 'user',
    content: trimmed,
    timestamp: new Date(),
  })

  isPlanning.value = true
  todos.value = []
  planGoal.value = ''

  try {
    await sendMessageApi(trimmed, (event) => {
      switch (event.type) {
        case 'plan':
          isPlanning.value = false
          planGoal.value = event.data.goal || ''
          todos.value = event.data.subtasks.map((subtask) => ({
            id: subtask.id,
            title: subtask.title,
            description: subtask.description,
            completed: false,
            executing: false,
          }))
          break
        case 'todo_start':
          todos.value = todos.value.map((todo) =>
            todo.id === event.id
              ? { ...todo, executing: true }
              : { ...todo, executing: false }
          )
          break
        case 'todo_done':
          todos.value = todos.value.map((todo) =>
            todo.id === event.id
              ? { ...todo, completed: true, executing: false }
              : todo
          )
          break
        case 'message':
          messages.value.push({
            id: `m${Date.now() + 1}`,
            role: 'assistant',
            content: event.content,
            timestamp: new Date(),
          })
          break
        case 'error':
          messages.value.push({
            id: `m${Date.now() + 1}`,
            role: 'assistant',
            content: `处理失败：${event.message}`,
            timestamp: new Date(),
          })
          break
        default:
          break
      }
    })
  } catch {
    messages.value.push({
      id: `m${Date.now() + 1}`,
      role: 'assistant',
      content: '消息发送失败，请确认后端服务已启动。',
      timestamp: new Date(),
    })
  } finally {
    isPlanning.value = false
  }
}

function openFile(file) {
  selectedFile.value = file
  panelOpen.value = true
}

function closePanel() {
  panelOpen.value = false
}
</script>

<template>
  <div class="app-layout">
    <TaskSidebar
      :tasks="tasks"
      :active-task-id="activeTaskId"
      @select="selectTask"
    />

    <main class="main-content" :class="{ 'panel-open': panelOpen }">
      <header class="main-header">
        <div class="header-info">
          <h1 class="task-title">{{ activeTask?.title }}</h1>
          <span class="task-status" :class="activeTask?.status">
            {{ activeTask?.status === 'completed' ? '已完成' : activeTask?.status === 'in_progress' ? '进行中' : '待开始' }}
          </span>
        </div>
      </header>

      <ChatArea
        :messages="messages"
        :outputs="activeTask?.outputs ?? []"
        :is-planning="isPlanning"
        :todos="todos"
        :plan-goal="planGoal"
        @open-file="openFile"
      />

      <ChatInput @send="sendMessage" />
    </main>

    <OutputPanel
      :open="panelOpen"
      :file="selectedFile"
      @close="closePanel"
    />

    <div
      v-if="panelOpen"
      class="panel-overlay"
      @click="closePanel"
    />
  </div>
</template>

<style scoped>
.app-layout {
  display: flex;
  height: 100vh;
  overflow: hidden;
  position: relative;
}

.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-width: 0;
  background: var(--bg-primary);
  transition: margin-right 0.3s ease;
}

.main-content.panel-open {
  margin-right: var(--panel-width);
}

.main-header {
  padding: 16px 24px;
  border-bottom: 1px solid var(--border-color);
  background: var(--bg-secondary);
}

.header-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.task-title {
  font-size: 16px;
  font-weight: 600;
}

.task-status {
  font-size: 12px;
  padding: 2px 8px;
  border-radius: 999px;
  font-weight: 500;
}

.task-status.completed {
  background: #dcfce7;
  color: #166534;
}

.task-status.in_progress {
  background: #dbeafe;
  color: #1e40af;
}

.task-status.pending {
  background: #f5f5f5;
  color: var(--text-secondary);
}

.panel-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.2);
  z-index: 90;
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}
</style>
