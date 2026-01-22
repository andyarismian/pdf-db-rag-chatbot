<template>
  <div class="layout-wrapper">
    <!-- Sidebar -->
    <aside class="sidebar">
      <div class="sidebar-header">
        <h4 class="mb-0">PDF RAG System</h4>
        <small class="text-muted">AI Document Assistant</small>
      </div>

      <nav class="sidebar-nav">
        <router-link to="/" class="nav-item">
          <i class="bi bi-chat-dots"></i>
          <span>Chat</span>
        </router-link>
        <router-link to="/documents" class="nav-item">
          <i class="bi bi-file-earmark-pdf"></i>
          <span>Documents</span>
        </router-link>
        <router-link to="/database" class="nav-item">
          <i class="bi bi-database"></i>
          <span>Database</span>
        </router-link>
      </nav>

      <div class="sidebar-footer">
        <small class="text-muted">v1.0.0</small>
      </div>
    </aside>

    <!-- Main Content -->
    <div class="main-content">
      <header class="topbar">
        <div class="d-flex align-items-center justify-content-between">
          <h5 class="mb-0">{{ pageTitle }}</h5>
          <div class="d-flex align-items-center gap-3">
            <span class="badge bg-success">Connected</span>
          </div>
        </div>
      </header>

      <main class="content-wrapper">
        <router-view v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </main>
    </div>
  </div>
</template>

<script>
import { computed } from 'vue'
import { useRoute } from 'vue-router'

export default {
  name: 'DefaultLayout',
  setup() {
    const route = useRoute()

    const pageTitle = computed(() => {
      const titles = {
        '/': 'Chat with Documents',
        '/documents': 'Document Management',
        '/database': 'Database Management'
      }
      return titles[route.path] || 'PDF RAG System'
    })

    return {
      pageTitle
    }
  }
}
</script>

<style scoped>
.layout-wrapper {
  display: flex;
  height: 100vh;
  overflow: hidden;
}

.sidebar {
  width: 260px;
  background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
  color: white;
  display: flex;
  flex-direction: column;
  box-shadow: 2px 0 10px rgba(0, 0, 0, 0.1);
}

.sidebar-header {
  padding: 2rem 1.5rem;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.sidebar-header h4 {
  color: white;
  font-weight: 600;
}

.sidebar-nav {
  flex: 1;
  padding: 1rem 0;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.875rem 1.5rem;
  color: rgba(255, 255, 255, 0.8);
  text-decoration: none;
  transition: all 0.2s;
  border-left: 3px solid transparent;
}

.nav-item:hover {
  background: rgba(255, 255, 255, 0.1);
  color: white;
}

.nav-item.router-link-active {
  background: rgba(255, 255, 255, 0.15);
  color: white;
  border-left-color: white;
}

.nav-item i {
  font-size: 1.25rem;
}

.sidebar-footer {
  padding: 1rem 1.5rem;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  text-align: center;
}

.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: #f8f9fa;
  overflow: hidden;
}

.topbar {
  background: white;
  padding: 1.25rem 2rem;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  border-bottom: 1px solid #e9ecef;
}

.content-wrapper {
  flex: 1;
  overflow-y: auto;
  padding: 2rem;
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
