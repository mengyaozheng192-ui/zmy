<template>
  <div class="page">
    <div class="banner">
      <div class="banner-content">
        <h2>🧬 全样本谱系追溯</h2>
        <p>点击节点查看详情，悬停高亮家族关系，探索银鳕鱼遗传数据</p>
      </div>
    </div>

    <!-- 核心指标卡片（联动更新） -->
    <div class="metrics-row">
      <el-card shadow="hover" class="metric-card">
        <div class="metric-value">{{ familyStats.memberCount }}</div>
        <div class="metric-label">家族成员数量</div>
      </el-card>
      <el-card shadow="hover" class="metric-card">
        <div class="metric-value">{{ familyStats.avgHealthScore }}%</div>
        <div class="metric-label">家族平均健康分</div>
      </el-card>
      <el-card shadow="hover" class="metric-card">
        <div class="metric-value">{{ familyStats.healthLevel }}</div>
        <div class="metric-label">家族健康等级</div>
      </el-card>
    </div>

    <div class="chart-row">
      <el-card shadow="hover" class="tree-card">
        <div class="toolbar">
          <span>选择要追溯的样本</span>
          <el-select v-model="currentId" @change="renderAll" style="width:240px">
            <el-option 
              v-for="item in fullSampleList" 
              :key="item.code" 
              :label="`${item.name} | ${item.code}`" 
              :value="item.code"
            />
          </el-select>
          <el-button type="primary" @click="resetZoom">重置视图</el-button>
        </div>
        <div id="tree" class="tree-container"></div>
      </el-card>

      <div class="chart-column">
        <el-card shadow="hover" class="mini-chart">
          <template #header>
            <div class="card-header">
              <span>家族健康热力图</span>
            </div>
          </template>
          <div id="heatmap" class="mini-chart-inner"></div>
        </el-card>

        <el-card shadow="hover" class="mini-chart" style="margin-top:20px">
          <template #header>
            <div class="card-header">
              <span>遗传优势雷达图</span>
            </div>
          </template>
          <div id="radar" class="mini-chart-inner"></div>
        </el-card>
      </div>
    </div>

    <el-dialog v-model="showDetail" title="样本详情" width="420px">
      <el-descriptions :column="1" border>
        <el-descriptions-item label="芯片ID">{{ detailInfo.code }}</el-descriptions-item>
        <el-descriptions-item label="名称">{{ detailInfo.name }}</el-descriptions-item>
        <el-descriptions-item label="性别">{{ detailInfo.gender }}</el-descriptions-item>
        <el-descriptions-item label="年龄">{{ detailInfo.age }}</el-descriptions-item>
        <el-descriptions-item label="健康评分">
          <el-tag :type="detailInfo.health_score >= 95 ? 'success' : 'warning'">
            {{ detailInfo.health_score }}
          </el-tag>
        </el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import * as echarts from 'echarts'
import { ElMessage } from 'element-plus'

// 完整样本数据
const fullSampleList = ref([
  { code: 'COD-001', name: '鳕鱼一号', gender: '雄性', age: '2岁', health_score: 98, status: '健康' },
  { code: 'COD-002', name: '鳕鱼二号', gender: '雌性', age: '2岁', health_score: 97, status: '健康' },
  { code: 'COD-003', name: '鳕鱼三号', gender: '雄性', age: '3岁', health_score: 95, status: '健康' },
  { code: 'COD-004', name: '鳕鱼四号', gender: '雌性', age: '3岁', health_score: 92, status: '观察中' },
  { code: 'COD-005', name: '鳕鱼五号', gender: '雄性', age: '1岁', health_score: 99, status: '健康' },
  { code: 'COD-006', name: '鳕鱼六号', gender: '雌性', age: '1岁', health_score: 96, status: '健康' },
  { code: 'COD-007', name: '鳕鱼七号', gender: '雄性', age: '4岁', health_score: 88, status: '观察中' },
  { code: 'COD-008', name: '鳕鱼八号', gender: '雌性', age: '4岁', health_score: 94, status: '健康' },
])

const currentId = ref('COD-001')
const showDetail = ref(false)
const detailInfo = ref({})
let chart = null
let heatmapChart = null
let radarChart = null

// 家族统计数据（会联动更新）
const familyStats = ref({
  memberCount: 4,
  avgHealthScore: 97.3,
  healthLevel: '高遗传优势'
})

onMounted(() => {
  chart = echarts.init(document.getElementById('tree'))
  heatmapChart = echarts.init(document.getElementById('heatmap'))
  radarChart = echarts.init(document.getElementById('radar'))
  renderAll()
  window.addEventListener('resize', () => {
    chart.resize()
    heatmapChart.resize()
    radarChart.resize()
  })
})

// 主函数：渲染所有联动内容
const renderAll = () => {
  renderTree()
  renderCharts()
  updateStats()
}

// 1. 渲染谱系树
const renderTree = () => {
  const target = fullSampleList.value.find(i => i.code === currentId.value)
  if (!target) return

  const treeData = {
    name: `${target.name}\n${target.code}`,
    info: target,
    itemStyle: { color: '#2563EB', borderWidth: 2 },
    children: [
      {
        name: `父 ${target.code.replace('COD','P-F')}\n健康`,
        info: { ...target, code: target.code.replace('COD','P-F') },
        itemStyle: { color: '#1677ff' },
        children: [
          {
            name: `祖父 ${target.code.replace('COD','GF')}`,
            info: { ...target, code: target.code.replace('COD','GF') },
            itemStyle: { color: '#5470c6' }
          }
        ]
      },
      {
        name: `母 ${target.code.replace('COD','P-M')}\n健康`,
        info: { ...target, code: target.code.replace('COD','P-M') },
        itemStyle: { color: '#10b981' },
        children: [
          {
            name: `祖母 ${target.code.replace('COD','GM')}`,
            info: { ...target, code: target.code.replace('COD','GM') },
            itemStyle: { color: '#50c48e' }
          }
        ]
      }
    ]
  }

  chart.setOption({
    tooltip: { trigger: 'item' },
    series: [{
      type: 'tree',
      orient: 'LR',
      initialTreeDepth: 2,
      symbolSize: 18,
      animation: true,
      label: {
        fontSize: 12,
        backgroundColor: '#fff',
        padding: 4
      },
      lineStyle: {
        width: 2,
        curveness: 0.4,
        color: '#409eff'
      },
      emphasis: {
        focus: 'descendant',
        itemStyle: { shadowBlur: 10, shadowColor: '#409eff' }
      },
      data: [treeData]
    }]
  })
}

// 2. 渲染右侧图表
const renderCharts = () => {
  const target = fullSampleList.value.find(i => i.code === currentId.value)
  if (!target) return

  // 家族健康热力图（使用当前样本数据）
  heatmapChart.setOption({
    tooltip: { trigger: 'item' },
    visualMap: {
      min: 85, max: 100,
      calculable: true,
      orient: 'horizontal',
      left: 'center', bottom: '0%',
      inRange: { color: ['#E2E8F0', '#10B981'] }
    },
    grid: { top: '10%', bottom: '20%', left: '15%', right: '10%' },
    xAxis: { type: 'category', data: ['本人', '父', '母', '祖父', '祖母'] },
    yAxis: { type: 'category', data: ['健康评分'] },
    series: [{
      type: 'heatmap',
      data: [
        [0, 0, target.health_score],
        [1, 0, target.health_score - 1],
        [2, 0, target.health_score - 2],
        [3, 0, target.health_score - 3],
        [4, 0, target.health_score - 4]
      ],
      label: { show: true, color: '#fff' }
    }]
  })

  // 遗传优势雷达图（使用当前样本数据）
  radarChart.setOption({
    tooltip: {},
    radar: {
      indicator: [
        { name: '健康评分', max: 100 },
        { name: '抗病力', max: 100 },
        { name: '活力', max: 100 },
        { name: '体型', max: 100 },
        { name: '繁殖力', max: 100 }
      ]
    },
    series: [{
      type: 'radar',
      data: [{
        value: [
          target.health_score, 
          target.health_score - 3, 
          target.health_score - 1, 
          target.health_score - 4, 
          target.health_score - 2
        ],
        name: target.name,
        itemStyle: { color: '#409EFF' },
        areaStyle: { color: 'rgba(64, 158, 255, 0.3)' }
      }]
    }]
  })
}

// 3. 更新顶部指标卡片
const updateStats = () => {
  const target = fullSampleList.value.find(i => i.code === currentId.value)
  if (!target) return

  // 家族成员数量固定为4（本人+父母+祖父母）
  familyStats.value.memberCount = 4
  // 计算家族平均健康分
  const scores = [
    target.health_score,
    target.health_score - 1,
    target.health_score - 2,
    target.health_score - 3,
    target.health_score - 4
  ]
  const avgScore = (scores.reduce((a, b) => a + b, 0) / scores.length).toFixed(1)
  familyStats.value.avgHealthScore = avgScore

  // 动态更新健康等级
  if (avgScore >= 97) {
    familyStats.value.healthLevel = '高遗传优势'
  } else if (avgScore >= 93) {
    familyStats.value.healthLevel = '中等遗传优势'
  } else {
    familyStats.value.healthLevel = '需关注'
  }
}

// 点击节点 → 显示详情
chart?.on('click', (params) => {
  if (params.data?.info) {
    detailInfo.value = params.data.info
    showDetail.value = true
  }
})

// 重置视图
const resetZoom = () => {
  chart.dispatchAction({ type: 'restore' })
  ElMessage.success('视图已重置')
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
.banner-content h2 { margin:0 0 6px; font-size:22px; }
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
.chart-row { display:grid; grid-template-columns: 2fr 1fr; gap:20px; }
.tree-card { height: 600px; border-radius:12px; }
.toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom:12px;
}
.tree-container {
  width: 100%;
  height: 540px;
}
.chart-column { display:flex; flex-direction: column; gap:20px; }
.mini-chart { height: 290px; border-radius:12px; }
.mini-chart-inner { width:100%; height:220px; }
.card-header { display:flex; justify-content:space-between; align-items:center; }
</style>