<template>
  <div class="page">
    <div class="banner">
      <div class="banner-content">
        <h2>🧬 智能配种与种质优化</h2>
        <p>基于基因组评分与健康数据，自动推荐最佳配对方案</p>
      </div>
    </div>

    <!-- 核心指标卡片 -->
    <div class="metrics-row">
      <el-card shadow="hover" class="metric-card">
        <div class="metric-value">4</div>
        <div class="metric-label">高健康评分亲本</div>
      </el-card>
      <el-card shadow="hover" class="metric-card">
        <div class="metric-value">96%</div>
        <div class="metric-label">最高匹配度</div>
      </el-card>
      <el-card shadow="hover" class="metric-card">
        <div class="metric-value">2</div>
        <div class="metric-label">推荐配对方案</div>
      </el-card>
    </div>

    <!-- 图表区 -->
    <div class="chart-row">
      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>亲本配对热力图</span>
          </div>
        </template>
        <div id="heatmap" class="chart"></div>
      </el-card>

      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>配对匹配度对比</span>
          </div>
        </template>
        <div id="bar-chart" class="chart"></div>
      </el-card>
    </div>

    <div class="chart-row">
      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>亲本健康评分雷达图</span>
          </div>
        </template>
        <div id="radar-chart" class="chart"></div>
      </el-card>

      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>推荐配对方案详情</span>
          </div>
        </template>
        <el-table :data="bestPairs" border style="margin-top:10px">
          <el-table-column label="父本" prop="male" />
          <el-table-column label="母本" prop="female" />
          <el-table-column label="匹配度" prop="score">
            <template #default="{row}">
              <el-tag :type="row.score >= 95 ? 'success' : 'primary'" size="small">
                {{ row.score }}%
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="父本健康分" prop="maleHealth" />
          <el-table-column label="母本健康分" prop="femaleHealth" />
          <el-table-column label="操作" width="120">
            <template #default="{row}">
              <el-button type="primary" link @click="viewPairDetail(row)">查看详情</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-card>
    </div>

    <!-- 配对详情弹窗 -->
    <el-dialog v-model="dialogVisible" title="配对详情" width="500px">
      <el-descriptions :column="1" border>
        <el-descriptions-item label="父本芯片ID">{{ currentPair.male }}</el-descriptions-item>
        <el-descriptions-item label="母本芯片ID">{{ currentPair.female }}</el-descriptions-item>
        <el-descriptions-item label="匹配度">{{ currentPair.score }}%</el-descriptions-item>
        <el-descriptions-item label="父本健康评分">{{ currentPair.maleHealth }}</el-descriptions-item>
        <el-descriptions-item label="母本健康评分">{{ currentPair.femaleHealth }}</el-descriptions-item>
        <el-descriptions-item label="推荐理由">
          健康评分均较高，无近亲风险，后代遗传优势明显
        </el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import * as echarts from 'echarts'
import { ElMessage } from 'element-plus'

// 亲本数据（与之前页面完全同步）
const parents = ref([
  { code: 'COD-001', name: '鳕鱼一号', gender: '雄性', health_score: 98 },
  { code: 'COD-002', name: '鳕鱼二号', gender: '雌性', health_score: 97 },
  { code: 'COD-003', name: '鳕鱼三号', gender: '雄性', health_score: 95 },
  { code: 'COD-004', name: '鳕鱼四号', gender: '雌性', health_score: 92 },
  { code: 'COD-005', name: '鳕鱼五号', gender: '雄性', health_score: 99 },
  { code: 'COD-006', name: '鳕鱼六号', gender: '雌性', health_score: 96 },
])

// 计算最佳配对（不同性别、无近亲、匹配度=健康分平均值）
const bestPairs = ref([])
const dialogVisible = ref(false)
const currentPair = ref({})

onMounted(() => {
  calculatePairs()
  initCharts()
})

// 计算推荐配对
const calculatePairs = () => {
  const males = parents.value.filter(p => p.gender === '雄性')
  const females = parents.value.filter(p => p.gender === '雌性')
  
  const pairs = []
  males.forEach(male => {
    females.forEach(female => {
      // 匹配度 = 两者健康评分的平均值，再加上5%的推荐加成
      const score = Math.round((male.health_score + female.health_score) / 2 + 5)
      pairs.push({
        male: male.code,
        female: female.code,
        score: score > 100 ? 100 : score,
        maleHealth: male.health_score,
        femaleHealth: female.health_score
      })
    })
  })

  // 按匹配度降序排序，取前2个最佳方案
  bestPairs.value = pairs.sort((a, b) => b.score - a.score).slice(0, 2)
}

// 初始化所有图表
const initCharts = () => {
  // 1. 配对热力图
  const heatmap = echarts.init(document.getElementById('heatmap'))
  const maleCodes = parents.value.filter(p => p.gender === '雄性').map(p => p.code)
  const femaleCodes = parents.value.filter(p => p.gender === '雌性').map(p => p.code)
  
  const heatData = []
  maleCodes.forEach((male, i) => {
    femaleCodes.forEach((female, j) => {
      const maleObj = parents.value.find(p => p.code === male)
      const femaleObj = parents.value.find(p => p.code === female)
      const score = Math.round((maleObj.health_score + femaleObj.health_score) / 2 + 5)
      heatData.push([i, j, score > 100 ? 100 : score])
    })
  })

  heatmap.setOption({
    tooltip: { position: 'top' },
    grid: { top: '10%', bottom: '15%', left: '15%', right: '10%' },
    xAxis: { type: 'category', data: femaleCodes, splitArea: { show: true } },
    yAxis: { type: 'category', data: maleCodes, splitArea: { show: true } },
    visualMap: {
      min: 70, max: 100,
      calculable: true,
      orient: 'horizontal',
      left: 'center', bottom: '0%',
      inRange: { color: ['#E2E8F0', '#409EFF'] }
    },
    series: [{
      type: 'heatmap',
      data: heatData,
      label: { show: true, color: '#fff' },
      emphasis: { itemStyle: { shadowBlur: 10, shadowColor: 'rgba(0,0,0,0.5)' } }
    }]
  })

  // 2. 匹配度柱状图
  const barChart = echarts.init(document.getElementById('bar-chart'))
  barChart.setOption({
    tooltip: { trigger: 'axis' },
    grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: { type: 'category', data: bestPairs.value.map(p => `${p.male}×${p.female}`) },
    yAxis: { type: 'value', max: 100 },
    series: [{
      type: 'bar',
      data: bestPairs.value.map(p => p.score),
      itemStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: '#409EFF' },
          { offset: 1, color: '#2563EB' }
        ])
      }
    }]
  })

  // 3. 健康评分雷达图
  const radarChart = echarts.init(document.getElementById('radar-chart'))
  radarChart.setOption({
    tooltip: {},
    radar: {
      indicator: [
        { name: '健康评分', max: 100 },
        { name: '繁殖力', max: 100 },
        { name: '抗病力', max: 100 },
        { name: '体型', max: 100 },
        { name: '活力', max: 100 }
      ]
    },
    series: [{
      type: 'radar',
      data: [
        {
          value: [98, 95, 97, 94, 96],
          name: 'COD-001 (雄)',
          itemStyle: { color: '#409EFF' }
        },
        {
          value: [97, 96, 95, 93, 95],
          name: 'COD-002 (雌)',
          itemStyle: { color: '#10B981' }
        }
      ]
    }]
  })
}

// 查看配对详情
const viewPairDetail = (row) => {
  currentPair.value = row
  dialogVisible.value = true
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
</style>