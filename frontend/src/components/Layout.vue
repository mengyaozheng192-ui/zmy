<template>
  <div class="layout">
    <el-container style="height: 100vh">
      <el-aside width="220px" style="background-color: #001528">
        <div class="logo">🐟 亲本智能选育系统</div>

        <el-menu
          default-active="/dashboard"
          router
          background-color="#001528"
          text-color="#fff"
          active-text-color="#409eff"
        >
          <el-menu-item index="/dashboard">
            <span>数据看板</span>
          </el-menu-item>
          <el-menu-item index="/parents">
            <span>亲本管理</span>
          </el-menu-item>
          <el-menu-item index="/pedigree">
            <span>谱系追溯</span>
          </el-menu-item>
          <el-menu-item index="/breed">
            <span>智能配种</span>
          </el-menu-item>
          <el-menu-item index="/batch">
            <span>批次管理</span>
          </el-menu-item>
          <el-menu-item index="/logs">
            <span>操作日志</span>
          </el-menu-item>
        </el-menu>
      </el-aside>

      <el-container>
        <el-header style="background: #fff; padding: 0 20px; border-bottom: 1px solid #eee">
          <div style="display: flex; justify-content: space-between; align-items: center; height: 60px">
            <span>欢迎使用银鳕鱼亲本智能选育系统</span>
            <el-button link @click="logout">退出登录</el-button>
          </div>
        </el-header>
        <el-main style="background: #f5f7fa; overflow: auto">
          <router-view />
        </el-main>
      </el-container>
    </el-container>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
const router = useRouter()

const logout = () => {
  localStorage.removeItem('token')
  router.push('/login')
}
</script>

<style scoped>
.logo {
  color: white;
  font-size: 16px;
  text-align: center;
  height: 60px;
  line-height: 60px;
  font-weight: bold;
}
.layout {
  height: 100vh;
}
</style>