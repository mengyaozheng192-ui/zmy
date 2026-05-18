<template>
  <div class="page">
    <div class="banner">
      <div class="banner-content">
        <h2>🐟 亲本管理 · 个体标记追溯</h2>
        <p>管理所有银鳕鱼亲本信息，支持芯片ID全流程追溯</p>
      </div>
    </div>

    <el-card shadow="hover" class="card action-bar">
      <div class="filter-bar">
        <el-input v-model="filter.code" placeholder="芯片ID/名称" style="width:220px" />
        <el-select v-model="filter.gender" placeholder="性别" style="width:120px">
          <el-option label="全部" value="" />
          <el-option label="雄性" value="雄性" />
          <el-option label="雌性" value="雌性" />
        </el-select>
        <el-select v-model="filter.status" placeholder="状态" style="width:120px">
          <el-option label="全部" value="" />
          <el-option label="健康" value="健康" />
          <el-option label="观察中" value="观察中" />
        </el-select>
        <el-button type="primary" @click="handleQuery">查询</el-button>
        <el-button @click="handleReset">重置</el-button>
        <el-button type="success" @click="openAddDialog">新增亲本</el-button>
      </div>
    </el-card>

    <el-card shadow="hover" class="card">
      <el-table :data="tableData" border stripe style="margin-top:12px">
        <el-table-column label="芯片ID" prop="code" width="120" />
        <el-table-column label="名称" prop="name" />
        <el-table-column label="性别" prop="gender" />
        <el-table-column label="年龄" prop="age" />
        <el-table-column label="健康评分" prop="health_score">
          <template #default="{row}">
            <el-tag :type="row.health_score >= 95 ? 'success' : 'warning'" size="small">
              {{ row.health_score }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="状态" prop="status" />
        <el-table-column label="操作" width="220">
          <template #default="{row}">
            <el-button link type="primary" @click="viewTrace(row)">全流程追溯</el-button>
            <el-button link type="success" @click="openEditDialog(row)">编辑</el-button>
            <el-button link type="danger" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <div class="chart-row">
      <el-card shadow="hover" class="chart-card">
        <template #header><span>亲本性别比例分布</span></template>
        <div ref="pieRef" class="chart" />
      </el-card>
      <el-card shadow="hover" class="chart-card">
        <template #header><span>亲本健康评分趋势</span></template>
        <div ref="barRef" class="chart" />
      </el-card>
    </div>

    <!-- 新增/编辑弹窗（带表型数据） -->
    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="580px">
      <el-form :model="form" label-width="100px">
        <el-form-item label="芯片ID">
          <el-input v-model="form.code" placeholder="请输入芯片ID" />
        </el-form-item>

        <!-- 一键读取表型数据 -->
        <el-form-item label="表型读取">
          <el-button type="primary" @click="loadPhenotype" :loading="loading">
            读取表型数据
          </el-button>
        </el-form-item>

        <el-form-item label="名称">
          <el-input v-model="form.name" placeholder="自动读取" />
        </el-form-item>
        <el-form-item label="性别">
          <el-radio-group v-model="form.gender">
            <el-radio label="雄性" />
            <el-radio label="雌性" />
          </el-radio-group>
        </el-form-item>
        <el-form-item label="年龄">
          <el-input v-model="form.age" placeholder="年龄" />
        </el-form-item>
        <el-form-item label="健康评分">
          <el-input v-model.number="form.health_score" readonly />
        </el-form-item>
        <el-form-item label="体长(mm)">
          <el-input v-model.number="form.length" readonly />
        </el-form-item>
        <el-form-item label="体高(mm)">
          <el-input v-model.number="form.height" readonly />
        </el-form-item>
        <el-form-item label="体重(g)">
          <el-input v-model.number="form.weight" readonly />
        </el-form-item>
        <el-form-item label="性腺发育">
          <el-input v-model="form.gonad" readonly />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="form.status">
            <el-option label="健康" value="健康" />
            <el-option label="观察中" value="观察中" />
          </el-select>
        </el-form-item>
      </el-form>

      <template #footer>
        <div class="dialog-footer">
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleConfirm">保存亲本</el-button>
        </div>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, nextTick } from 'vue'
import * as echarts from 'echarts'
import { ElMessage } from 'element-plus'
import request from '../utils/request'

const filter = ref({ code: '', gender: '', status: '' })
const tableData = ref([])
const dialogVisible = ref(false)
const dialogTitle = ref('新增亲本')
const loading = ref(false)

// 8 个亲本的基础数据
const initialParents = [
  { code: 'COD-001', name: '鳕鱼一号', gender: '雄性', age: '2岁', health_score: 98, status: '健康', length: 820, height: 310, weight: 4200, gonad: '成熟' },
  { code: 'COD-002', name: '鳕鱼二号', gender: '雌性', age: '2岁', health_score: 97, status: '健康', length: 810, height: 305, weight: 4100, gonad: '成熟' },
  { code: 'COD-003', name: '鳕鱼三号', gender: '雄性', age: '3岁', health_score: 95, status: '健康', length: 840, height: 320, weight: 4500, gonad: '成熟' },
  { code: 'COD-004', name: '鳕鱼四号', gender: '雌性', age: '3岁', health_score: 92, status: '观察中', length: 830, height: 315, weight: 4400, gonad: '成熟' },
  { code: 'COD-005', name: '鳕鱼五号', gender: '雄性', age: '1岁', health_score: 99, status: '健康', length: 780, height: 290, weight: 3800, gonad: '未成熟' },
  { code: 'COD-006', name: '鳕鱼六号', gender: '雌性', age: '1岁', health_score: 96, status: '健康', length: 770, height: 285, weight: 3700, gonad: '未成熟' },
  { code: 'COD-007', name: '鳕鱼七号', gender: '雄性', age: '4岁', health_score: 88, status: '观察中', length: 860, height: 330, weight: 4800, gonad: '成熟' },
  { code: 'COD-008', name: '鳕鱼八号', gender: '雌性', age: '4岁', health_score: 94, status: '健康', length: 850, height: 325, weight: 4700, gonad: '成熟' },
]

const form = ref({
  code: '',
  name: '',
  gender: '雄性',
  age: '',
  health_score: 95,
  length: '',
  height: '',
  weight: '',
  gonad: '',
  status: '健康'
})

// 图表实例
let pieChart = null
let barChart = null
const pieRef = ref(null)
const barRef = ref(null)

// ======================
// 核心：读取表型数据
// ======================
const loadPhenotype = async () => {
  if (!form.value.code) {
    ElMessage.warning('请输入芯片ID')
    return
  }
  loading.value = true
  try {
    const res = await request.get(`/phenotype/${form.value.code}`)
    if (res.code === 200) {
      const d = res.data
      form.value.name = d.name || ''
      form.value.gender = d.gender || '雄性'
      form.value.health_score = d.score || 95
      form.value.length = d.length || ''
      form.value.height = d.height || ''
      form.value.weight = d.weight || ''
      form.value.gonad = d.gonad || ''
      form.value.status = d.status || '健康'
      ElMessage.success('表型数据读取成功')
    } else {
      ElMessage.error('未找到该芯片的表型数据')
    }
  } catch (e) {
    ElMessage.error('读取失败')
  } finally {
    loading.value = false
  }
}

// 保存（新增/编辑）
const handleConfirm = async () => {
  // 新增：直接加入列表，同时调用后端接口
  try {
    await request.post('/parent/add', {
      code: form.value.code,
      name: form.value.name,
      gender: form.value.gender,
      age: form.value.age,
      score: form.value.health_score,
      status: form.value.status,
      length: form.value.length,
      height: form.value.height,
      weight: form.value.weight,
      gonad: form.value.gonad
    })
    ElMessage.success('保存成功')
    dialogVisible.value = false
    loadList() // 刷新列表和图表
  } catch (e) {
    ElMessage.error('保存失败')
  }
}

// 加载列表（优先用后端数据，后端为空时用初始数据）
const loadList = async () => {
  try {
    const res = await request.get('/parents')
    if (res.code === 200 && res.data.length > 0) {
      tableData.value = res.data.map(p => ({
        code: p.code,
        name: p.name,
        gender: p.gender,
        age: p.birth || '',
        health_score: p.score,
        status: p.status,
        length: p.length,
        height: p.height,
        weight: p.weight,
        gonad: p.gonad
      }))
    } else {
      // 后端为空，用初始数据
      tableData.value = [...initialParents]
    }
  } catch (e) {
    // 接口失败时，直接用初始数据
    tableData.value = [...initialParents]
  }
  initCharts()
}

const openAddDialog = () => {
  dialogTitle.value = '新增亲本'
  form.value = {
    code: '', name: '', gender: '雄性', age: '',
    health_score: 95, length: '', height: '', weight: '', gonad: '', status: '健康'
  }
  dialogVisible.value = true
}

const openEditDialog = (row) => {
  form.value = { ...row }
  dialogTitle.value = '编辑亲本'
  dialogVisible.value = true
}

const handleQuery = () => {
  // 过滤逻辑
  let filtered = [...initialParents]
  if (filter.value.code) {
    filtered = filtered.filter(p => p.code.includes(filter.value.code) || p.name.includes(filter.value.code))
  }
  if (filter.value.gender) {
    filtered = filtered.filter(p => p.gender === filter.value.gender)
  }
  if (filter.value.status) {
    filtered = filtered.filter(p => p.status === filter.value.status)
  }
  tableData.value = filtered
  initCharts()
  ElMessage.success('查询成功')
}

const handleReset = () => {
  filter.value = { code: '', gender: '', status: '' }
  loadList()
}

const viewTrace = (row) => {
  ElMessage.success(`查看 ${row.code} 追溯`)
}

const handleDelete = (row) => {
  tableData.value = tableData.value.filter(p => p.code !== row.code)
  initCharts()
  ElMessage.warning(`删除 ${row.code}`)
}

// 初始化图表
const initCharts = () => {
  if (pieRef.value) {
    if (pieChart) pieChart.dispose()
    pieChart = echarts.init(pieRef.value)
    const male = tableData.value.filter(i => i.gender === '雄性').length
    const female = tableData.value.filter(i => i.gender === '雌性').length
    pieChart.setOption({
      tooltip: { trigger: 'item' },
      series: [{
        type: 'pie', radius: ['40%', '70%'],
        data: [
          { value: male, name: '雄性', itemStyle: { color: '#2563EB' } },
          { value: female, name: '雌性', itemStyle: { color: '#F59E0B' } }
        ]
      }]
    })
  }

  if (barRef.value) {
    if (barChart) barChart.dispose()
    barChart = echarts.init(barRef.value)
    const names = tableData.value.map(i => i.name)
    const scores = tableData.value.map(i => i.health_score)
    barChart.setOption({
      tooltip: { trigger: 'axis' },
      xAxis: { type: 'category', data: names },
      yAxis: { type: 'value', max: 100 },
      series: [{ type: 'bar', data: scores, itemStyle: { color: '#10B981' } }]
    })
  }
}

// 窗口自适应
const resizeCharts = () => {
  pieChart?.resize()
  barChart?.resize()
}

onMounted(async () => {
  await nextTick()
  loadList()
  window.addEventListener('resize', resizeCharts)
})

onUnmounted(() => {
  if (pieChart) pieChart.dispose()
  if (barChart) barChart.dispose()
  window.removeEventListener('resize', resizeCharts)
})
</script>

<style scoped>
.page { padding: 0; }
.banner {
  background: linear-gradient(90deg, #1E40AF, #3B82F6);
  padding: 24px; color: white; border-radius:12px; margin-bottom:20px;
}
.banner-content h2 { margin:0 0 8px 0; font-size:22px; }
.filter-bar { display:flex; gap:10px; align-items:center; flex-wrap:wrap; }
.card { border-radius:12px; margin-bottom:20px; }
.chart-row { display:grid; grid-template-columns:1fr 1fr; gap:20px; }
.chart-card { height:350px; }
.chart { width:100%; height:280px; }
.dialog-footer { display:flex; justify-content:flex-end; gap:10px; }
</style>