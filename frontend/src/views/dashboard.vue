<template>
  <div class="dashboard">
    <div class="banner">
      <div class="banner-content">
        <h2>🐟 选苗数据看板</h2>
        <p>实时监控银鳕鱼亲本生长状况，全面掌握选苗数据</p>
        <div class="banner-btns">
          <el-button type="primary" @click="refreshData">刷新数据</el-button>
          <el-button type="default">导出报告</el-button>
        </div>
      </div>
    </div>

    <div class="kpi-row">
      <el-card shadow="hover" class="kpi-card" v-for="item in kpis" :key="item.title">
        <div class="kpi-content">
          <div class="kpi-value">{{ item.value }}</div>
          <div class="kpi-title">{{ item.title }}</div>
          <div class="kpi-change" :style="{color: item.changeColor}">
            {{ item.change }}
          </div>
        </div>
      </el-card>
    </div>

    <div class="chart-row">
      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>基因组评分趋势分析</span>
            <div class="header-actions">
              <el-tag size="small" type="success">实时更新</el-tag>
              <el-button link size="small">设置预警</el-button>
            </div>
          </div>
        </template>
        <div ref="trendRef" class="chart"></div>
      </el-card>

      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>性状遗传分布</span>
            <el-button link size="small">详细分析</el-button>
          </div>
        </template>
        <div ref="pieRef" class="chart"></div>
      </el-card>
    </div>

    <div class="quick-row">
      <el-card shadow="hover" class="quick-card">
        <template #header>
          <span>功能快速访问</span>
          <el-button type="primary" size="small">查看更多</el-button>
        </template>
        <div class="quick-grid">
          <div class="quick-item" v-for="item in quickFuncs" :key="item.name">
            <div>
              <div class="quick-name">{{ item.name }}</div>
              <div class="quick-desc">{{ item.desc }}</div>
            </div>
            <span>→</span>
          </div>
        </div>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, nextTick } from 'vue'
import * as echarts from 'echarts'
import { ElMessage } from 'element-plus'
import request from '../utils/request'

const kpis = ref([
  { title: '亲本筛选数', value: '156', change: '↑ 12.5%', changeColor: '#10B981' },
  { title: '个体标记数', value: '8,423', change: '↑ 15.3%', changeColor: '#10B981' },
  { title: 'AI分选准确率', value: '95.8%', change: '↑ 8.2%', changeColor: '#10B981' },
  { title: '种质优化提升', value: '30%+', change: '↑ 5.1%', changeColor: '#10B981' },
])

const quickFuncs = ref([
  { name: '个体标记追溯', desc: '电子芯片标记，实现全流程追溯' },
  { name: '种质优化分析', desc: 'ML算法分析，持续优化种质特性' },
  { name: '精准亲本筛选', desc: '基因组选择，识别优良性状亲本' },
  { name: 'AI智能分选', desc: '视觉识别自动分选，优化群体质量' },
  { name: '生长数据追踪', desc: '追踪个体生长，构建生长模型' },
  { name: '育种数据报告', desc: '生成育种数据分析报告' },
])

const trendRef = ref(null)
const pieRef = ref(null)

// 图表实例，全局唯一
let trendChart = null
let pieChart = null

// 核心：加一个锁，防止重复初始化
let isInit = false

const initCharts = () => {
  // 如果已经初始化过，直接返回
  if (isInit) return
  isInit = true

  // 趋势图
  if (trendRef.value) {
    // 先销毁旧实例（兜底）
    if (trendChart) trendChart.dispose()
    trendChart = echarts.init(trendRef.value)
    trendChart.setOption({
      tooltip: { trigger: 'axis' },
      legend: {
        data: ['高抗病性', '快生长', '高产量', '肉质优良', '环境耐受'],
        bottom: 0
      },
      grid: { left: '3%', right: '4%', bottom: '15%', containLabel: true },
      xAxis: {
        type: 'category',
        boundaryGap: false,
        data: ['1月','2月','3月','4月','5月','6月','7月','8月','9月','10月','11月','12月']
      },
      yAxis: { type: 'value', max: 50 },
      series: [
        { name: '高抗病性', type: 'line', smooth: true, data: [15,18,22,25,20,30,35,28,38,35,32,30], itemStyle: { color: '#2563EB' } },
        { name: '快生长', type: 'line', smooth: true, data: [10,12,16,20,18,25,30,22,32,30,28,26], itemStyle: { color: '#06B6D4' } },
        { name: '高产量', type: 'line', smooth: true, data: [8,10,14,16,12,20,22,18,25,24,22,20], itemStyle: { color: '#10B981' } },
        { name: '肉质优良', type: 'line', smooth: true, data: [5,8,12,15,10,16,18,15,22,23,20,18], itemStyle: { color: '#F59E0B' } },
        { name: '环境耐受', type: 'line', smooth: true, data: [20,25,28,32,26,35,38,32,45,48,42,38], itemStyle: { color: '#8B5CF6' } },
      ]
    })
  }

  // 饼图
  if (pieRef.value) {
    if (pieChart) pieChart.dispose()
    pieChart = echarts.init(pieRef.value)
    pieChart.setOption({
      tooltip: { trigger: 'item' },
      series: [{
        type: 'pie',
        radius: ['40%', '70%'],
        avoidLabelOverlap: false,
        data: [
          { value: 35, name: '高抗病性', itemStyle: { color: '#2563EB' } },
          { value: 25, name: '快生长', itemStyle: { color: '#06B6D4' } },
          { value: 20, name: '高产量', itemStyle: { color: '#10B981' } },
          { value: 12, name: '环境耐受', itemStyle: { color: '#F59E0B' } },
          { value: 8, name: '其他性状', itemStyle: { color: '#8B5CF6' } },
        ]
      }]
    })
  }
}

const fetchDashboardData = async () => {
  try {
    const res = await request.get('/dashboard')
    console.log('数据加载成功', res)
  } catch (err) {
    console.log('数据加载失败')
  }
}

const resizeCharts = () => {
  trendChart?.resize()
  pieChart?.resize()
}

onMounted(async () => {
  await nextTick()
  initCharts()
  fetchDashboardData()
  window.addEventListener('resize', resizeCharts)
})

onUnmounted(() => {
  // 组件销毁时，彻底销毁图表实例
  if (trendChart) {
    trendChart.dispose()
    trendChart = null
  }
  if (pieChart) {
    pieChart.dispose()
    pieChart = null
  }
  window.removeEventListener('resize', resizeCharts)
  // 重置初始化锁，防止下次进入页面失效
  isInit = false
})

const refreshData = () => {
  fetchDashboardData().then(() => {
    ElMessage.success('数据已刷新')
  })
}
</script>

<style scoped>
.dashboard { padding: 20px; }
.banner {
  background: linear-gradient(90deg, #1E40AF, #3B82F6);
  padding: 24px;
  color: white;
  border-radius: 12px;
  margin-bottom: 20px;
}
.banner-content h2 { margin:0 0 8px 0; font-size:22px; }
.banner-content p { margin:0 0 16px 0; opacity:0.9; }
.banner-btns { display:flex; gap:12px; }
.kpi-row { display:grid; grid-template-columns: repeat(4, 1fr); gap:16px; margin-bottom:20px; }
.kpi-card { padding:16px; border-radius:12px; }
.kpi-content { flex:1; }
.kpi-value { font-size:24px; font-weight:700; color:#1E293B; margin-bottom:4px; }
.kpi-title { font-size:14px; color:#64748B; margin-bottom:4px; }
.kpi-change { font-size:12px; }
.chart-row { display:grid; grid-template-columns: 1.5fr 1fr; gap:20px; margin-bottom:20px; }
.chart-card { border-radius:12px; }
.chart { width:100%; height:320px; }
.card-header { display:flex; justify-content:space-between; align-items:center; }
.header-actions { display:flex; gap:8px; align-items:center; }
.quick-row { margin-bottom:20px; }
.quick-grid { display:grid; grid-template-columns: repeat(3, 1fr); gap:16px; padding:16px 0; }
.quick-item { display:flex; align-items:center; justify-content:space-between; gap:12px; padding:12px; border-radius:8px; cursor:pointer; transition: background 0.2s; }
.quick-item:hover { background:#F1F5F9; }
.quick-name { font-size:14px; font-weight:500; color:#1E293B; }
.quick-desc { font-size:12px; color:#64748B; margin-top:2px; }
</style>