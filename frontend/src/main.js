import { createApp } from 'vue'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import App from './App.vue'
import router from './router'
import axios from 'axios'

const app = createApp(App)
// 配置axios基础路径，解决跨域
axios.defaults.baseURL = 'http://127.0.0.1:8000'
// 允许跨域携带cookie（可选）
axios.defaults.withCredentials = true

app.use(ElementPlus)
app.use(router)
app.mount('#app')

// 全局挂载axios（可选，方便组件内使用）
app.config.globalProperties.$axios = axios