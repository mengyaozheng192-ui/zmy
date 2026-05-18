<template>
  <div class="page">
    <el-card shadow="hover">
      <template #header><span>系统全局设置</span></template>
      <el-tabs>
        <el-tab-pane label="显示设置">
          <el-form label-width="180">
            <el-form-item label="显示谱系深度"><el-input-number v-model="set.depth" /></el-form-item>
            <el-form-item label="自动刷新"><el-switch v-model="set.autoRefresh" /></el-form-item>
            <el-form-item label="开启暗色模式"><el-switch v-model="set.dark" /></el-form-item>
          </el-form>
        </el-tab-pane>
        <el-tab-pane label="权限设置">
          <el-form label-width="180">
            <el-form-item label="允许新增亲本"><el-switch v-model="set.allowAdd" /></el-form-item>
            <el-form-item label="允许删除数据"><el-switch v-model="set.allowDel" /></el-form-item>
          </el-form>
        </el-tab-pane>
      </el-tabs>
      <div style="margin-top:20px;text-align:center">
        <el-button type="primary">保存设置</el-button>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref } from 'vue'
const set = ref({
  depth: 3,
  autoRefresh: true,
  dark: false,
  allowAdd: true,
  allowDel: false
})
</script>

<style scoped>
.page { padding: 10px; }
</style>