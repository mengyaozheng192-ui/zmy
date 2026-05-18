// request.js
import axios from 'axios'

const request = axios.create({
  baseURL: 'http://127.0.0.1:8000/api',
  timeout: 5000
})

// 请求拦截器：自动带上 token + 校验 token 是否存在
request.interceptors.request.use(
  config => {
    // 排除登录接口（不需要 token）
    if (config.url !== '/login') {
      const token = localStorage.getItem('token')
      if (!token) {
        // 没有 token 直接跳登录页
        localStorage.removeItem('token')
        window.location.href = '/login'
        return Promise.reject(new Error('未登录，请先登录'))
      }
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  error => {
    return Promise.reject(error)
  }
)

// 响应拦截器：保持原有逻辑
request.interceptors.response.use(
  response => {
    return response.data
  },
  error => {
    if (error.response && error.response.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export default request