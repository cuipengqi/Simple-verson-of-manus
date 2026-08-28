<script setup>
defineProps({
  tasks: {
    type: Array,
    required: true,
  },
  activeTaskId: {
    type: String,
    required: true,
  },
})

defineEmits(['select'])

const statusIcon = {
  completed: '✓',
  in_progress: '●',
  pending: '○',
}
</script>

<template>
  <aside class="task-sidebar">
    <div class="sidebar-header">
      <div class="logo">
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
          <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="2"/>
          <path d="M8 12h8M12 8v8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
        </svg>
        <span class="logo-text">Manus</span>
      </div>
      <button class="new-task-btn" title="新建任务">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M12 5v14M5 12h14" stroke-linecap="round"/>
        </svg>
      </button>
    </div>

    <div class="sidebar-section">
      <h2 class="section-title">任务列表</h2>
      <ul class="task-list">
        <li
          v-for="task in tasks"
          :key="task.id"
          class="task-item"
          :class="{ active: task.id === activeTaskId }"
          @click="$emit('select', task.id)"
        >
          <span class="task-icon" :class="task.status">
            {{ statusIcon[task.status] }}
          </span>
          <div class="task-info">
            <span class="task-name">{{ task.title }}</span>
            <span class="task-meta">{{ task.updatedAt }}</span>
          </div>
          <span v-if="task.outputs.length" class="file-count">
            {{ task.outputs.length }}
          </span>
        </li>
      </ul>
    </div>
  </aside>
</template>

<style scoped>
.task-sidebar {
  width: var(--sidebar-width);
  flex-shrink: 0;
  background: var(--bg-sidebar);
  border-right: 1px solid var(--border-color);
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.sidebar-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 16px 12px;
  border-bottom: 1px solid var(--border-color);
}

.logo {
  display: flex;
  align-items: center;
  gap: 8px;
  font-weight: 600;
  font-size: 16px;
}

.new-task-btn {
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: var(--radius-sm);
  color: var(--text-secondary);
  transition: background 0.15s, color 0.15s;
}

.new-task-btn:hover {
  background: var(--bg-hover);
  color: var(--text-primary);
}

.sidebar-section {
  flex: 1;
  overflow-y: auto;
  padding: 12px 8px;
}

.section-title {
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--text-muted);
  padding: 4px 8px 8px;
}

.task-list {
  list-style: none;
}

.task-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 12px;
  border-radius: var(--radius-sm);
  cursor: pointer;
  transition: background 0.15s;
  margin-bottom: 2px;
}

.task-item:hover {
  background: var(--bg-hover);
}

.task-item.active {
  background: var(--bg-secondary);
  box-shadow: var(--shadow-sm);
}

.task-icon {
  width: 20px;
  height: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  flex-shrink: 0;
}

.task-icon.completed {
  color: #16a34a;
}

.task-icon.in_progress {
  color: var(--accent);
}

.task-icon.pending {
  color: var(--text-muted);
}

.task-info {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.task-name {
  font-size: 13px;
  font-weight: 500;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.task-meta {
  font-size: 11px;
  color: var(--text-muted);
}

.file-count {
  font-size: 11px;
  background: var(--bg-hover);
  color: var(--text-secondary);
  padding: 2px 6px;
  border-radius: 999px;
  flex-shrink: 0;
}

.task-item.active .file-count {
  background: var(--bg-primary);
}
</style>
