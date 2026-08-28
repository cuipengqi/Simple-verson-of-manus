<script setup>
import { ref, watch, nextTick } from 'vue'
import TodoList from './TodoList.vue'

const props = defineProps({
  messages: {
    type: Array,
    required: true,
  },
  outputs: {
    type: Array,
    default: () => [],
  },
  isPlanning: {
    type: Boolean,
    default: false,
  },
  todos: {
    type: Array,
    default: () => [],
  },
  planGoal: {
    type: String,
    default: '',
  },
})

defineEmits(['open-file'])

const chatContainer = ref(null)

watch(
  () => [props.messages.length, props.isPlanning, props.todos],
  async () => {
    await nextTick()
    if (chatContainer.value) {
      chatContainer.value.scrollTop = chatContainer.value.scrollHeight
    }
  }
)

function formatTime(date) {
  return date.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
}

const fileIcon = {
  markdown: '📝',
  csv: '📊',
  html: '🌐',
  js: '⚡',
  default: '📄',
}
</script>

<template>
  <div ref="chatContainer" class="chat-area">
    <div class="messages">
      <div
        v-for="msg in messages"
        :key="msg.id"
        class="message-row"
        :class="msg.role"
      >
        <div v-if="msg.role === 'assistant'" class="avatar assistant-avatar">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none">
            <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="1.5"/>
            <circle cx="12" cy="10" r="3" fill="currentColor"/>
            <path d="M7 17c0-2.8 2.2-5 5-5s5 2.2 5 5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
        </div>

        <div class="message-bubble" :class="msg.role">
          <p class="message-text">{{ msg.content }}</p>
          <span class="message-time">{{ formatTime(msg.timestamp) }}</span>
        </div>

        <div v-if="msg.role === 'user'" class="avatar user-avatar">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor">
            <circle cx="12" cy="8" r="4"/>
            <path d="M4 20c0-4 3.6-7 8-7s8 3 8 7"/>
          </svg>
        </div>
      </div>

      <div v-if="isPlanning" class="message-row assistant thinking-row">
        <div class="avatar assistant-avatar">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none">
            <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="1.5"/>
            <circle cx="12" cy="10" r="3" fill="currentColor"/>
            <path d="M7 17c0-2.8 2.2-5 5-5s5 2.2 5 5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
        </div>

        <div class="message-bubble assistant thinking-bubble">
          <span class="thinking-text">规划中</span>
          <span class="thinking-dots" aria-hidden="true">
            <span class="dot">.</span>
            <span class="dot">.</span>
            <span class="dot">.</span>
          </span>
        </div>
      </div>

      <div v-if="todos.length" class="message-row assistant todo-row">
        <div class="avatar assistant-avatar">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none">
            <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="1.5"/>
            <circle cx="12" cy="10" r="3" fill="currentColor"/>
            <path d="M7 17c0-2.8 2.2-5 5-5s5 2.2 5 5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
        </div>
        <TodoList :todos="todos" :goal="planGoal" />
      </div>
    </div>

    <div v-if="outputs.length" class="outputs-section">
      <h3 class="outputs-title">产出文件</h3>
      <div class="output-files">
        <button
          v-for="file in outputs"
          :key="file.id"
          class="output-file-card"
          @click="$emit('open-file', file)"
        >
          <span class="file-icon">{{ fileIcon[file.type] || fileIcon.default }}</span>
          <div class="file-info">
            <span class="file-name">{{ file.name }}</span>
            <span class="file-type">{{ file.type.toUpperCase() }}</span>
          </div>
          <svg class="open-icon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M9 18l6-6-6-6" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.chat-area {
  flex: 1;
  overflow-y: auto;
  padding: 24px;
  display: flex;
  flex-direction: column;
}

.messages {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 20px;
  max-width: 800px;
  width: 100%;
  margin: 0 auto;
}

.message-row {
  display: flex;
  align-items: flex-start;
  gap: 12px;
}

.message-row.user {
  flex-direction: row;
  justify-content: flex-end;
}

.message-row.assistant {
  justify-content: flex-start;
}

.todo-row {
  align-items: flex-start;
}

.todo-row :deep(.todo-list) {
  flex: 1;
  min-width: 0;
}

.avatar {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.assistant-avatar {
  background: var(--bg-secondary);
  border: 1px solid var(--border-color);
  color: var(--text-secondary);
}

.user-avatar {
  background: var(--bg-user-msg);
  color: white;
}

.message-bubble {
  max-width: 70%;
  padding: 12px 16px;
  border-radius: var(--radius-md);
  position: relative;
}

.message-bubble.user {
  background: var(--bg-user-msg);
  color: white;
  border-bottom-right-radius: 4px;
}

.message-bubble.assistant {
  background: var(--bg-secondary);
  border: 1px solid var(--border-color);
  border-bottom-left-radius: 4px;
  box-shadow: var(--shadow-sm);
}

.message-text {
  line-height: 1.6;
  white-space: pre-wrap;
  word-break: break-word;
}

.message-time {
  display: block;
  font-size: 11px;
  margin-top: 6px;
  opacity: 0.6;
}

.thinking-bubble {
  display: flex;
  align-items: baseline;
  gap: 1px;
  color: var(--text-secondary);
}

.thinking-text {
  font-size: 14px;
}

.thinking-dots {
  display: inline-flex;
  align-items: flex-end;
  height: 1em;
}

.thinking-dots .dot {
  font-size: 20px;
  line-height: 1;
  font-weight: 700;
  animation: dot-bounce 1.4s infinite ease-in-out;
}

.thinking-dots .dot:nth-child(2) {
  animation-delay: 0.2s;
}

.thinking-dots .dot:nth-child(3) {
  animation-delay: 0.4s;
}

@keyframes dot-bounce {
  0%,
  60%,
  100% {
    opacity: 0.25;
    transform: translateY(0);
  }
  30% {
    opacity: 1;
    transform: translateY(-5px);
  }
}

.outputs-section {
  max-width: 800px;
  width: 100%;
  margin: 24px auto 0;
  padding-top: 24px;
  border-top: 1px solid var(--border-color);
}

.outputs-title {
  font-size: 12px;
  font-weight: 600;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: 12px;
}

.output-files {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.output-file-card {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  background: var(--bg-secondary);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-sm);
  text-align: left;
  transition: border-color 0.15s, box-shadow 0.15s;
  width: 100%;
}

.output-file-card:hover {
  border-color: var(--accent);
  box-shadow: var(--shadow-sm);
}

.file-icon {
  font-size: 20px;
}

.file-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.file-name {
  font-size: 13px;
  font-weight: 500;
  color: var(--text-primary);
}

.file-type {
  font-size: 11px;
  color: var(--text-muted);
}

.open-icon {
  color: var(--text-muted);
  flex-shrink: 0;
}

.output-file-card:hover .open-icon {
  color: var(--accent);
}
</style>
