<script setup>
defineProps({
  todos: {
    type: Array,
    default: () => [],
  },
  goal: {
    type: String,
    default: '',
  },
})
</script>

<template>
  <div class="todo-list">
    <div class="todo-header">
      <span class="todo-label">执行清单</span>
      <span v-if="goal" class="todo-goal">{{ goal }}</span>
    </div>
    <ul class="todo-items">
      <li
        v-for="todo in todos"
        :key="todo.id"
        class="todo-item"
        :class="{ completed: todo.completed, executing: todo.executing }"
      >
        <span class="todo-check">
          <svg
            v-if="todo.completed"
            width="16"
            height="16"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            stroke-width="2.5"
          >
            <path d="M20 6L9 17l-5-5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <span v-else-if="todo.executing" class="executing-dot" />
          <span v-else class="pending-dot" />
        </span>
        <div class="todo-content">
          <span class="todo-title">{{ todo.title }}</span>
          <span v-if="todo.description" class="todo-desc">{{ todo.description }}</span>
        </div>
      </li>
    </ul>
  </div>
</template>

<style scoped>
.todo-list {
  width: 100%;
  max-width: 800px;
  margin: 0 auto;
  padding: 16px;
  background: var(--bg-secondary);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-sm);
}

.todo-header {
  display: flex;
  flex-direction: column;
  gap: 4px;
  margin-bottom: 12px;
}

.todo-label {
  font-size: 12px;
  font-weight: 600;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.todo-goal {
  font-size: 13px;
  color: var(--text-secondary);
}

.todo-items {
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.todo-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  padding: 10px 12px;
  border-radius: var(--radius-sm);
  background: var(--bg-primary);
  transition: background 0.2s, opacity 0.2s;
}

.todo-item.executing {
  background: #eff6ff;
  border: 1px solid #bfdbfe;
}

.todo-item.completed {
  opacity: 0.75;
}

.todo-item.completed .todo-title {
  text-decoration: line-through;
  color: var(--text-secondary);
}

.todo-check {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-top: 1px;
}

.todo-item.completed .todo-check {
  color: #16a34a;
}

.pending-dot {
  width: 14px;
  height: 14px;
  border: 2px solid var(--border-color);
  border-radius: 50%;
}

.executing-dot {
  width: 14px;
  height: 14px;
  border: 2px solid var(--accent);
  border-top-color: transparent;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.todo-content {
  display: flex;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
}

.todo-title {
  font-size: 13px;
  font-weight: 500;
  color: var(--text-primary);
}

.todo-desc {
  font-size: 12px;
  color: var(--text-muted);
  line-height: 1.4;
}
</style>
