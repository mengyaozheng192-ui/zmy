<template>
  <div class="dashboard-page">
    <!-- 你原来的所有内容 👇 保留不动 -->
    <div class="stats-row">
      <el-card shadow="hover" class="stat-card" v-for="stat in stats" :key="stat.title">
        <div class="stat-content">
          <div class="stat-icon" :style="{background: stat.bg}">
            <el-icon :size="24"><component :is="stat.icon" /></el-icon>
          </div>
          <div class="stat-info">
            <div class="stat-value">{{ stat.value }}</div>
            <div class="stat-label">{{ stat.title }}</div>
          </div>
        </div>
      </el-card>
    </div>

    <div class="chart-row">
      <el-card shadow="hover" class="chart-card">
        <template #header>
          <div class="card-header">
            <span>年度亲本数量趋势</span>
          </div>
        </template>
        <div class="chart-wrapper">
          <div id="trend-chart" style="width:100%;height:300px;"></div>
        </div>
      </el-card>
    </div>

    <!-- ===================== 以下是【新增功能】，不影响你原来代码 ===================== -->
    <el-card style="margin-top:24px">
      <template #header>
        <div class="search-head">
          <span>全部亲本实时数据表</span>
          <el-button type="success" @click="refreshParentData">🔄 刷新数据</el-button>
        </div>
      </template>

      <div class="search-bar">
        <el-input v-model="searchKey" placeholder="快速查询：编号 / 位置" style="width:320px" />
        <el-button type="primary" @click="jumpToSearch">查询并跳转</el-button>
      </div>

      <el-table :data="showList" border style="width:100%;margin-top:12px">
        <el-table-column prop="code" label="亲本编号" />
        <el-table-column prop="name" label="名称" />
        <el-table-column prop="source" label="来源" />
        <el-table-column prop="score" label="健康评分" />
        <el-table-column prop="position" label="实时位置" />
        <el-table-column label="操作">
          <template #default="{ row }">
            <el-button type="primary" link @click="toTrace(row)">追溯</el-button>
            <el-button type="success" link @click="toGrowth(row)">生长曲线</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import * as echarts from 'echarts'
import { User, List, DataLine, PieChart } from '@element-plus/icons-vue'
import { useRouter } from 'vue-router'
const router = useRouter()

// -------------------- 你原来的代码 完全保留 --------------------
const stats = ref([
  { title: '亲本总数', value: '128', icon: User, bg: 'linear-gradient(135deg, #1890ff 0%, #40a9ff 100%)' },
  { title: '鱼苗总数', value: '2340', icon: List, bg: 'linear-gradient(135deg, #52c41a 0%, #73d13d 100%)' },
  { title: '追溯记录', value: '896', icon: DataLine, bg: 'linear-gradient(135deg, #722ed1 0%, #9254de 100%)' },
  { title: '健康率', value: '98.5%', icon: PieChart, bg: 'linear-gradient(135deg, #fa8c16 0%, #ffa940 100%)' },
])

onMounted(() => {
  const chartDom = document.getElementById('trend-chart')
  const myChart = echarts.init(chartDom)
  myChart.setOption({
    tooltip: { trigger: 'axis' },
    grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: { type: 'category', boundaryGap: false, data: ['1月','2月','3月','4月','5月','6月','7月'] },
    yAxis: { type: 'value' },
    series: [{
      name: '亲本数量', type: 'line', smooth: true,
      data: [60,72,88,95,108,115,128],
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0,0,0,1,[
          { offset:0, color:'rgba(24,144,255,0.4)' },
          { offset:1, color:'rgba(24,144,255,0.05)' }
        ])
      },
      lineStyle: { color: '#1890ff', width: 2 }
    }]
  })
})

// -------------------- 新增功能：亲本总表 + 查询 + 跳转 --------------------
const searchKey = ref('')
const parentList = ref([
  { code: "COD-001", name: "雄性亲本1", source: "南极A区", score: 96.1, position: "第1养殖区" },
  { code: "COD-002", name: "雌性亲本1", source: "南极B区", score: 95.3, position: "第2养殖区" },
  { code: "COD-003", name: "雄性亲本2", source: "大西洋", score: 93.5, position: "第3养殖区" },
  { code: "COD-004", name: "雌性亲本2", source: "太平洋", score: 94.7, position: "第4养殖区" },
  { code: "COD-005", name: "雄性亲本3", source: "人工选育", score: 92.0, position: "第5养殖区" },
  { code: "COD-006", name: "雌性亲本3", source: "南极C区", score: 97.2, position: "第6养殖区" },
  { code: "COD-007", name: "雄性亲本4", source: "野生原种", score: 98.1, position: "第7养殖区" },
  { code: "COD-008", name: "雌性亲本4", source: "南极D区", score: 91.4, position: "第8养殖区" },
  { code: "COD-009", name: "雄性亲本5", source: "大西洋", score: 90.8, position: "第9养殖区" },
  { code: "COD-010", name: "雌性亲本5", source: "太平洋", score: 89.6, position: "第10养殖区" },
])

const showList = computed(() => {
  return parentList.value.filter(item =>
    item.code.includes(searchKey.value) || item.position.includes(searchKey.value)
  )
})

const refreshParentData = () => {
  parentList.value.forEach(item => {
    item.score = (85 + Math.random() * 14).toFixed(1)
    item.position = `动态位置 ${Math.floor(Math.random() * 20 + 1)} 号区`
  })
}

const toTrace = (row) => router.push({ path: '/trace', query: { code: row.code } })
const toGrowth = (row) => router.push({ path: '/growth', query: { code: row.code } })
const jumpToSearch = () => router.push({ path: '/parents', query: { key: searchKey.value } })
</script>

<style scoped>
/* 你原来的样式不动 */
.dashboard-page { display: flex; flex-direction: column; gap: 24px; }
.stats-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; }
.stat-card { border-radius: 12px; border: none; background: rgba(255,255,255,0.9); }
.stat-content { display: flex; align-items: center; gap: 16px; }
.stat-icon { width: 60px; height: 60px; border-radius: 12px; display: flex; align-items: center; justify-content: center; color: white; }
.stat-info .stat-value { font-size: 28px; font-weight: 700; color: #0f2c60; }
.stat-info .stat-label { font-size: 14px; color: #666; margin-top: 4px; }
.chart-card { border-radius: 12px; border: none; background: rgba(255,255,255,0.9); }
.card-header { font-size: 16px; font-weight: 600; color: #0f2c60; }

/* 新增样式 */
.search-head { display: flex; justify-content: space-between; align-items: center; }
.search-bar { display: flex; gap: 10px; align-items: center; }
</style>