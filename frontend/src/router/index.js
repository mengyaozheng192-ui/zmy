// index.js (路由配置文件)
import { createRouter, createWebHistory } from 'vue-router'
import Layout from '../components/Layout.vue'

// 路由配置：给所有需要登录的路由统一加 requiresAuth: true
const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
    meta: { requiresAuth: false } // 登录页不需要授权
  },
  {
    path: '/',
    component: Layout,
    redirect: '/dashboard',
    meta: { requiresAuth: true }, // 布局页下所有子路由都需要授权
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('../views/dashboard.vue'),
        meta: { requiresAuth: true } // 显式标记 dashboard 需要登录
      },
      {
        path: '/pedigree',
        name: 'Pedigree',
        component: () => import('../views/Pedigree.vue'),
        meta: { requiresAuth: true }
      },
      {
        path: 'parents',
        name: 'Parents',
        component: () => import('../views/Parents.vue'),
        meta: { requiresAuth: true }
      },
      {
        path: 'breed',
        name: 'Breed',
        component: () => import('../views/Breed.vue'),
        meta: { requiresAuth: true }
      },
      {
        path: 'batch',
        name: 'Batch',
        component: () => import('../views/Batch.vue'),
        meta: { requiresAuth: true }
      },
      {
        path: 'logs',
        name: 'Logs',
        component: () => import('../views/Logs.vue'),
        meta: { requiresAuth: true }
      }
    ]
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: () => import('../views/Notfound.vue'),
    meta: { requiresAuth: true } // 404页也需要登录才能看
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫：统一校验登录状态
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const requiresAuth = to.meta.requiresAuth ?? true // 默认为需要授权

  // 1. 如果页面需要授权，但没有token → 强制跳登录页
  if (requiresAuth && !token) {
    next('/login')
    return
  }

  // 2. 如果已经登录，访问登录页 → 跳首页
  if (to.path === '/login' && token) {
    next('/dashboard')
    return
  }

  // 3. 其他情况正常放行
  next()
})

export default router