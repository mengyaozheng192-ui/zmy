<template>
  <div class="page">
    <div class="banner">
      <div class="banner-content">
        <h2>📋 系统操作日志</h2>
        <p>记录所有用户操作行为，支持时间筛选与操作趋势分析</p>
      </div>
    </div>

    <!-- 核心指标卡片 -->
    <div class="metrics-row">
      <el-card shadow="hover" class="metric-card">
        <div class="metric-value">{{ logs.length }}</div>
        <div class="metric-label">总操作次数</div>
      </el-card>
      <el-card shadow="hover" class="metric-card">
        <div class="metric-value">2</div>
        <div class="metric-label">今日活跃用户</div>
      </el-card>
      <el-card shadow="hover" class="metric-card">
        <div class="metric-value">查看亲本管理</div>
        <div class="metric-label">高频操作</div>
      </el-card>
    </div>

    <!-- 图表区 -->
    <div class="chart-row">
      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>日操作量趋势</span>
          </div>
        </template>
        <div id="line-chart" class="chart"></div>
      </el-card>

      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>操作类型分布</span>
          </div>
        </template>
        <div id="pie-chart" class="chart"></div>
      </el-card>
    </div>

    <!-- 日志表格区 -->
    <el-card shadow="hover" class="card">
      <div class="filter-bar">
        <el-input placeholder="操作内容" style="width:200px" />
        <el-date-picker type="date" placeholder="选择日期" style="width:150px" />
        <el-button type="primary">筛选</el-button>
        <el-button>导出日志</el-button>
      </div>
      <el-table :data="logs" border stripe style="margin-top:12px">
        <el-table-column label="用户" prop="username" />
        <el-table-column label="操作内容" prop="action" />
        <el-table-column label="时间" prop="time" />
        <el-table-column label="IP地址" prop="ip" />
        <el-table-column label="操作结果" prop="status">
          <template #default="{row}">
            <el-tag :type="row.status === '成功' ? 'success' : 'danger'" size="small">
              {{ row.status }}
            </el-tag>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import * as echarts from 'echarts'

// 与前面页面同步的完整日志数据
const logs = ref([
  { username: 'admin', action: '登录系统', time: '2025-04-25 10:00:00', ip: '192.168.1.100', status: '成功' },
  { username: 'admin', action: '查看亲本管理', time: '2025-04-25 10:05:00', ip: '192.168.1.100', status: '成功' },
  { username: 'admin', action: '新增亲本 COD-005', time: '2025-04-25 10:10:00', ip: '192.168.1.100', status: '成功' },
  { username: 'admin', action: '修改批次 BATCH-2025-001', time: '2025-04-25 10:15:00', ip: '192.168.1.100', status: '成功' },
  { username: 'admin', action: '查看智能配种', time: '2025-04-25 10:20:00', ip: '192.168.1.100', status: '成功' },
  { username: 'admin', action: '查看谱系追溯', time: '2025-04-25 10:25:00', ip: '192.168.1.100', status: '成功' },
  { username: 'user01', action: '登录系统', time: '2025-04-25 14:00:00', ip: '192.168.1.101', status: '成功' },
  { username: 'user01', action: '查看批次管理', time: '2025-04-25 14:05:00', ip: '192.168.1.101', status: '成功' },
])

onMounted(() => {
  initCharts()
})

// 初始化图表
const initCharts = () => {
  // 1. 日操作量趋势折线图
  const lineChart = echarts.init(document.getElementById('line-chart'))
  lineChart.setOption({
    tooltip: { trigger: 'axis' },
    grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: { type: 'category', data: ['4-20', '4-21', '4-22', '4-23', '4-24', '4-25'] },
    yAxis: { type: 'value', name: '操作次数' },
    series: [{
      type: 'line',
      smooth: true,
      data: [2, 3, 1, 4, 2, 8],
      lineStyle: { color: '#409EFF', width: 3 },
      itemStyle: { color: '#409EFF' },
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: 'rgba(64, 158, 255, 0.5)' },
          { offset: 1, color: 'rgba(64, 158, 255, 0.1)' }
        ])
      }
    }]
  })

  // 2. 操作类型分布饼图
  const pieChart = echarts.init(document.getElementById('pie-chart'))
  pieChart.setOption({
    tooltip: { trigger: 'item' },
    series: [{
      type: 'pie',
      radius: ['40%', '70%'],
      avoidLabelOverlap: false,
      data: [
        { value: 3, name: '登录/退出', itemStyle: { color: '#409EFF' } },
        { value: 2, name: '亲本管理', itemStyle: { color: '#10B981' } },
        { value: 2, name: '批次管理', itemStyle: { color: '#F59E0B' } },
        { value: 1, name: '其他操作', itemStyle: { color: '#64748B' } }
      ]
    }]
  })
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
</style>