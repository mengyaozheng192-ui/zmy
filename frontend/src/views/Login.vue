<template>
  <div class="login-container">
    <div class="login-box">
      <h2>银鳕鱼亲本追溯系统</h2>
      <div class="input-box">
        <input v-model="username" placeholder="账号" :disabled="loading">
      </div>
      <div class="input-box">
        <input v-model="password" type="password" placeholder="密码" :disabled="loading">
      </div>
      <button @click="handleLogin" :disabled="loading">
        {{ loading ? '登录中...' : '登录' }}
      </button>
      <div class="err-msg" v-if="errMsg">{{ errMsg }}</div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { loginApi } from '../api/login.js'

const router = useRouter()
const username = ref('admin')
const password = ref('123456')
const loading = ref(false)
const errMsg = ref('')

const handleLogin = async () => {
  // 简单校验
  if (!username.value || !password.value) {
    errMsg.value = '账号和密码不能为空'
    return
  }

  loading.value = true
  errMsg.value = ''

  try {
    // 调用登录接口
    const res = await loginApi({
      username: username.value,
      password: password.value
    })

    if (res.code === 200) {
      // 登录成功：存 token 跳首页
      localStorage.setItem('token', res.token)
      router.push('/dashboard')
    } else {
      errMsg.value = res.msg || '登录失败，请检查账号密码'
    }
  } catch (error) {
    console.error('登录错误：', error)
    errMsg.value = '网络错误或服务器未启动'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  background: #f5f7fa;
}
.login-box {
  width: 400px;
  padding: 40px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 0 20px rgba(0,0,0,0.1);
}
.login-box h2 {
  text-align: center;
  margin-bottom: 30px;
  color: #333;
}
.input-box {
  margin-bottom: 20px;
}
input {
  width: 100%;
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 15px;
}
button {
  width: 100%;
  padding: 12px;
  background: #2d8cf0;
  color: white;
  border: none;
  border-radius: 6px;
  font-size: 16px;
  cursor: pointer;
}
.err-msg {
  color: red;
  text-align: center;
  margin-top: 10px;
}
</style>