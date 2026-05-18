<template>
  <div class="parent-page">
    <el-card>
      <template #header>
        <div class="header">
          <span>亲本管理</span>
          <el-button type="primary" @click="openAdd">+ 新增亲本</el-button>
          <el-button type="success" @click="refreshTable">🔄 刷新</el-button>
        </div>
      </template>

      <el-table :data="tableData" border>
        <el-table-column prop="code" label="编号" />
        <el-table-column prop="name" label="名称" />
        <el-table-column prop="source" label="来源" />
        <el-table-column prop="score" label="健康评分" />
        <el-table-column prop="position" label="实时位置" />
        <el-table-column label="操作">
          <el-button link type="primary" @click="toTrace(row)">追溯</el-button>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="addVisible" title="新增亲本">
      <el-form :model="newForm">
        <el-form-item label="编号"><el-input v-model="newForm.code" /></el-form-item>
        <el-form-item label="名称"><el-input v-model="newForm.name" /></el-form-item>
        <el-form-item label="来源"><el-input v-model="newForm.source" /></el-form-item>
        <el-form-item label="位置"><el-input v-model="newForm.position" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="addVisible=false">取消</el-button>
        <el-button type="primary" @click="addParent">确认添加</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

const router = useRouter()
const addVisible = ref(false)

const tableData = ref([
  { code: "COD-001", name: "雄性亲本1", source: "南极A区", score: 96.1, position: "第1号养殖区" },
  { code: "COD-002", name: "雌性亲本1", source: "南极B区", score: 95.3, position: "第2号养殖区" },
  { code: "COD-003", name: "雄性亲本2", source: "大西洋", score: 93.5, position: "第3号养殖区" },
  { code: "COD-004", name: "雌性亲本2", source: "太平洋", score: 94.7, position: "第4号养殖区" },
  { code: "COD-005", name: "雄性亲本3", source: "人工选育", score: 92.0, position: "第5号养殖区" },
  { code: "COD-006", name: "雌性亲本3", source: "南极C区", score: 97.2, position: "第6号养殖区" },
  { code: "COD-007", name: "雄性亲本4", source: "野生原种", score: 98.1, position: "第7号养殖区" },
  { code: "COD-008", name: "雌性亲本4", source: "南极D区", score: 91.4, position: "第8号养殖区" },
  { code: "COD-009", name: "雄性亲本5", source: "大西洋", score: 90.8, position: "第9号养殖区" },
  { code: "COD-010", name: "雌性亲本5", source: "太平洋", score: 89.6, position: "第10号养殖区" },
])

const newForm = ref({
  code: "", name: "", source: "", position: ""
})

const openAdd = () => {
  addVisible.value = true
}

const addParent = () => {
  tableData.value.push({
    ...newForm.value,
    score: (85 + Math.random() * 15).toFixed(1)
  })
  addVisible.value = false
  ElMessage.success('添加成功')
}

const refreshTable = () => {
  tableData.value.forEach(item => {
    item.score = (85 + Math.random() * 15).toFixed(1)
    item.position = `动态位置 ${Math.floor(Math.random() * 20 + 1)} 号`
  })
  ElMessage.success('数据已刷新')
}

const toTrace = (row) => {
  router.push({ path: '/trace', query: { code: row.code } })
}
</script>

<style scoped>
.parent-page { padding: 20px; }
.header { display: flex; justify-content: space-between; }
</style>