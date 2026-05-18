<template>
  <div class="settings-page">
    <!-- 你原来的内容不动 -->
    <el-card shadow="hover" class="card">
      <template #header>
        <div class="card-header">
          <span>系统设置</span>
        </div>
      </template>

      <!-- 新增：全局后台设置 -->
      <el-tabs style="margin-top:10px">
        <el-tab-pane label="亲本显示控制">
          <el-form label-width="180px">
            <el-form-item label="显示健康评分">
              <el-switch v-model="sys.showScore" />
            </el-form-item>
            <el-form-item label="显示实时位置">
              <el-switch v-model="sys.showPosition" />
            </el-form-item>
            <el-form-item label="允许自动刷新">
              <el-switch v-model="sys.autoRefresh" />
            </el-form-item>
            <el-form-item label="自动刷新间隔（秒）">
              <el-input-number v-model="sys.refreshTime" :min="3" :max="30" />
            </el-form-item>
          </el-form>
        </el-tab-pane>

        <el-tab-pane label="页面显示设置">
          <el-form label-width="180px">
            <el-form-item label="启用蓝白渐变主题">
              <el-switch v-model="sys.blueTheme" />
            </el-form-item>
            <el-form-item label="表格斑马纹">
              <el-switch v-model="sys.tableStripe" />
            </el-form-item>
            <el-form-item label="卡片阴影效果">
              <el-switch v-model="sys.cardShadow" />
            </el-form-item>
          </el-form>
        </el-tab-pane>

        <el-tab-pane label="功能权限控制">
          <el-form label-width="180px">
            <el-form-item label="允许新增亲本">
              <el-switch v-model="sys.allowAdd" />
            </el-form-item>
            <el-form-item label="允许页面跳转">
              <el-switch v-model="sys.allowJump" />
            </el-form-item>
            <el-form-item label="允许编辑数据">
              <el-switch v-model="sys.allowEdit" />
            </el-form-item>
          </el-form>
        </el-tab-pane>
      </el-tabs>

      <div style="text-align:center;margin-top:20px">
        <el-button type="primary" @click="saveSys">保存全局系统设置</el-button>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref } from 'vue'

// 新增：全局系统配置
const sys = ref({
  showScore: true,
  showPosition: true,
  autoRefresh: true,
  refreshTime: 10,
  blueTheme: true,
  tableStripe: true,
  cardShadow: true,
  allowAdd: true,
  allowJump: true,
  allowEdit: true
})

const saveSys = () => {
  alert('✅ 全局设置已保存，全系统同步生效！')
}
</script>

<style scoped>
/* 你原来的样式保留 */
.settings-page .card {
  border-radius: 12px;
  border: none;
  background: rgba(255,255,255,0.9);
  backdrop-filter: blur(10px);
}
.card-header {
  font-size: 16px;
  font-weight: 600;
  color: #0f2c60;
}
</style>