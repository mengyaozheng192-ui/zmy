<template>
  <div class="page">
    <div class="banner">
      <div class="banner-content">
        <h2>📦 繁殖批次管理 · 子代全流程追溯</h2>
        <p>可视化追踪产卵量、孵化率、子代数量，掌握每一批次的繁殖情况</p>
      </div>
    </div>

    <!-- 核心指标卡片 -->
    <div class="metrics-row">
      <el-card shadow="hover" class="metric-card">
        <div class="metric-value">2550</div>
        <div class="metric-label">累计产卵总量</div>
      </el-card>
      <el-card shadow="hover" class="metric-card">
        <div class="metric-value">93.5%</div>
        <div class="metric-label">平均孵化率</div>
      </el-card>
      <el-card shadow="hover" class="metric-card">
        <div class="metric-value">2385</div>
        <div class="metric-label">累计成活子代</div>
      </el-card>
    </div>

    <!-- 图表区 -->
    <div class="chart-row">
      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>批次产卵量对比</span>
          </div>
        </template>
        <div id="bar-chart" class="chart"></div>
      </el-card>

      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>孵化率趋势变化</span>
          </div>
        </template>
        <div id="line-chart" class="chart"></div>
      </el-card>
    </div>

    <div class="chart-row">
      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>批次子代存活分布</span>
          </div>
        </template>
        <div id="pie-chart" class="chart"></div>
      </el-card>

      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>批次详情管理</span>
          </div>
        </template>
        <div class="filter-bar">
          <el-input placeholder="批次号" style="width:200px" />
          <el-select placeholder="父本ID" style="width:150px">
            <el-option label="全部" value="" />
            <el-option label="COD-001" value="COD-001" />
            <el-option label="COD-003" value="COD-003" />
          </el-select>
          <el-button type="primary">筛选</el-button>
        </div>
        <el-table :data="batchList" border style="margin-top:12px">
          <el-table-column label="批次号" prop="batch_no" />
          <el-table-column label="父本ID" prop="father_id" />
          <el-table-column label="母本ID" prop="mother_id" />
          <el-table-column label="产卵量" prop="egg_count" />
          <el-table-column label="孵化率" prop="hatch_rate">
            <template #default="{row}">
              <el-tag :type="row.hatch_rate >= 95 ? 'success' : 'warning'" size="small">
                {{ row.hatch_rate }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="成活子代" prop="survived_count" />
          <el-table-column label="操作" width="120">
            <template #default="{row}">
              <el-button type="primary" link @click="viewDetail(row)">查看追溯</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-card>
    </div>

    <!-- 批次详情弹窗 -->
    <el-dialog v-model="dialogVisible" title="批次全流程追溯" width="600px">
      <div class="detail-content">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="批次号">{{ currentBatch.batch_no }}</el-descriptions-item>
          <el-descriptions-item label="父本">{{ currentBatch.father_id }}</el-descriptions-item>
          <el-descriptions-item label="母本">{{ currentBatch.mother_id }}</el-descriptions-item>
          <el-descriptions-item label="产卵量">{{ currentBatch.egg_count }}</el-descriptions-item>
          <el-descriptions-item label="孵化率">{{ currentBatch.hatch_rate }}</el-descriptions-item>
          <el-descriptions-item label="成活子代">{{ currentBatch.survived_count }}</el-descriptions-item>
        </el-descriptions>
        <div style="margin-top:20px">
          <p style="font-weight:bold; margin-bottom:10px;">子代存活分布</p>
          <div id="sub-chart" style="width:100%; height:200px;"></div>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import * as echarts from 'echarts'
import { ElMessage } from 'element-plus'

// 批次数据（与表格同步）
const batchList = ref([
  { batch_no: 'BATCH-2025-001', father_id: 'COD-001', mother_id: 'COD-002', egg_count: 1200, hatch_rate: '92%', survived_count: 1104 },
  { batch_no: 'BATCH-2025-002', father_id: 'COD-003', mother_id: 'COD-004', egg_count: 1350, hatch_rate: '95%', survived_count: 1282 }
])

const dialogVisible = ref(false)
const currentBatch = ref({})

onMounted(() => {
  initCharts()
})

// 初始化所有图表
const initCharts = () => {
  // 1. 产卵量柱状图
  const barChart = echarts.init(document.getElementById('bar-chart'))
  barChart.setOption({
    tooltip: { trigger: 'axis' },
    grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: { type: 'category', data: batchList.value.map(b => b.batch_no) },
    yAxis: { type: 'value', name: '产卵量' },
    series: [{
      type: 'bar',
      data: batchList.value.map(b => b.egg_count),
      itemStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: '#409EFF' },
          { offset: 1, color: '#2563EB' }
        ])
      }
    }]
  })

  // 2. 孵化率折线图
  const lineChart = echarts.init(document.getElementById('line-chart'))
  lineChart.setOption({
    tooltip: { trigger: 'axis' },
    grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: { type: 'category', data: batchList.value.map(b => b.batch_no) },
    yAxis: { type: 'value', name: '孵化率(%)', max: 100 },
    series: [{
      type: 'line',
      smooth: true,
      data: batchList.value.map(b => parseFloat(b.hatch_rate)),
      lineStyle: { color: '#10B981', width: 3 },
      itemStyle: { color: '#10B981' },
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: 'rgba(16, 185, 129, 0.5)' },
          { offset: 1, color: 'rgba(16, 185, 129, 0.1)' }
        ])
      }
    }]
  })

  // 3. 子代存活分布饼图
  const pieChart = echarts.init(document.getElementById('pie-chart'))
  pieChart.setOption({
    tooltip: { trigger: 'item' },
    series: [{
      type: 'pie',
      radius: ['40%', '70%'],
      avoidLabelOverlap: false,
      data: batchList.value.map(b => ({
        value: b.survived_count,
        name: b.batch_no,
        itemStyle: { color: '#409EFF' }
      }))
    }]
  })
}

// 查看批次详情
const viewDetail = (row) => {
  currentBatch.value = row
  dialogVisible.value = true
  
  // 弹窗内的子代存活子图
  setTimeout(() => {
    const subChart = echarts.init(document.getElementById('sub-chart'))
    subChart.setOption({
      tooltip: { trigger: 'axis' },
      grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
      xAxis: { type: 'category', data: ['存活', '损耗'] },
      yAxis: { type: 'value' },
      series: [{
        type: 'bar',
        data: [row.survived_count, row.egg_count - row.survived_count],
        itemStyle: {
          color: function(params) {
            return params.dataIndex === 0 ? '#10B981' : '#F59E0B'
          }
        }
      }]
    })
  }, 100)
}
</script>

<style scoped>
.page { padding: 0; }
.banner {
  background: linear-gradient(90deg, #1E40AF, #3B82F6);
  padding: 24px;
  color: white;
  border-radius: 12px;
  margin-bottom: 20px;
}
.banner-content h2 { margin:0 0 8px 0; font-size:22px; }
.banner-content p { margin:0; opacity:0.9; }
.metrics-row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  margin-bottom: 20px;
}
.metric-card { text-align: center; border-radius:12px; }
.metric-value { font-size: 28px; font-weight: bold; color: #2563EB; margin: 10px 0; }
.metric-label { color: #64748B; font-size: 14px; margin-bottom:10px; }
.chart-row { display:grid; grid-template-columns: 1fr 1fr; gap:20px; margin-bottom:20px; }
.chart-card { height:400px; border-radius:12px; }
.chart { width:100%; height:320px; }
.card-header { display:flex; justify-content:space-between; align-items:center; }
.filter-bar { display: flex; gap: 10px; align-items: center; margin-bottom:12px; flex-wrap:wrap; }
.detail-content { padding: 10px 0; }
</style>