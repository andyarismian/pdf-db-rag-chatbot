import { createRouter, createWebHistory } from 'vue-router'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import ChatView from '@/views/ChatView.vue'
import DocumentListView from '@/views/DocumentListView.vue'
import DatabaseView from '@/views/DatabaseView.vue'

const routes = [
  {
    path: '/',
    component: DefaultLayout,
    children: [
      {
        path: '',
        name: 'Chat',
        component: ChatView,
        meta: {
          title: 'PDF Chat RAG - Chat',
        },
      },
      {
        path: '/documents',
        name: 'Documents',
        component: DocumentListView,
        meta: {
          title: 'PDF Chat RAG - Documents',
        },
      },
      {
        path: '/database',
        name: 'Database',
        component: DatabaseView,
        meta: {
          title: 'PDF Chat RAG - Database',
        },
      },
    ],
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: '/',
  },
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
  scrollBehavior() {
    return { top: 0 }
  },
})

router.beforeEach((to, from, next) => {
  const pageTitle = to.meta.title || 'PDF Chat RAG'
  document.title = pageTitle
  next()
})

export default router

