<template>
  <div class="trace-page">
    <el-card shadow="hover" class="card">
      <template #header>
        <div class="card-header">
          <span>银鳕鱼亲本追溯</span>
          <el-button type="success" @click="refreshData">🔄 刷新数据</el-button>
        </div>
      </template>

      <div class="search-section">
        <el-select v-model="fryCode" style="width:300px">
          <el-option label="鱼苗 COD-FRY-001" value="COD-FRY-001" />
          <el-option label="鱼苗 COD-FRY-002" value="COD-FRY-002" />
          <el-option label="鱼苗 COD-FRY-003" value="COD-FRY-003" />
        </el-select>
        <el-button type="primary" @click="doTrace">开始追溯</el-button>
      </div>

      <div v-if="traceData" class="result-section">
        <el-tree :data="treeData" default-expand-all class="tree-box" />
        <div class="info-grid">
          <el-card v-for="(item,i) in infoList" :key="i" class="info-card">
            <div class="title">{{ item.title }}</div>
            <div class="text">编号：{{ item.code }}</div>
            <div class="text">来源：{{ item.source }}</div>
            <div class="text">评分：{{ item.score }}</div>
            <div class="text">位置：{{ item.position }}</div>
          </el-card>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'

const fryCode = ref('COD-FRY-001')
const traceData = ref(null)
const treeData = ref([])
const infoList = ref([])

const parentList = [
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
]

const doTrace = () => {
  traceData.value = { fry: fryCode.value }
  buildTree()
  buildInfo()
  ElMessage.success('追溯成功')
}

const refreshData = () => {
  parentList.forEach(item => {
    item.score = (85 + Math.random() * 15).toFixed(1)
    item.position = `动态位置 - ${Math.floor(Math.random() * 20 + 1)}号区`
  })
  doTrace()
  ElMessage.success('数据已刷新！位置/评分已变化')
}

const buildTree = () => {
  treeData.value = [{
    label: `鱼苗：${fryCode.value}`,
    children: [
      { label: `父本：${parentList[0].code} | ${parentList[0].score}分`,
        children: [{ label: `位置：${parentList[0].position}` }]
      },
      { label: `母本：${parentList[1].code} | ${parentList[1].score}分`,
        children: [{ label: `位置：${parentList[1].position}` }]
      },
    ]
  }]
}

const buildInfo = () => {
  infoList.value = [
    { title: '父本', code: parentList[0].code, source: parentList[0].source, score: parentList[0].score, position: parentList[0].position },
    { title: '母本', code: parentList[1].code, source: parentList[1].source, score: parentList[1].score, position: parentList[1].position },
    { title: '祖父', code: parentList[2].code, source: parentList[2].source, score: parentList[2].score, position: parentList[2].position },
    { title: '祖母', code: parentList[3].code, source: parentList[3].source, score: parentList[3].score, position: parentList[3].position },
  ]
}

doTrace()
</script>

<style scoped>
.trace-page { padding: 20px; }
.card { border-radius: 12px; }
.card-header { display: flex; justify-content: space-between; }
.search-section { display: flex; gap: 10px; margin-bottom: 20px; }
.tree-box { margin-bottom: 20px; }
.info-grid { display: grid; grid-template-columns: repeat(4,1fr); gap: 16px; }
.info-card { border-radius: 10px; }
.title { font-weight: bold; margin-bottom: 8px; color: #0f2c60; }
.text { margin: 4px 0; font-size: 13px; }
</style>