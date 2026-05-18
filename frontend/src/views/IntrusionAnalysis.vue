<template>
  <div class="growth-page">
    <el-card shadow="hover" class="card">
      <template #header>
        <div class="card-header">
          <span>银鳕鱼生长曲线</span>
        </div>
      </template>

      <div class="select-bar">
        <el-select v-model="selectedFry" placeholder="选择鱼苗编号" style="width:240px" @change="loadChart">
          <el-option label="COD-FRY-001" value="1" />
          <el-option label="COD-FRY-002" value="2" />
        </el-select>
      </div>

      <div class="chart-wrapper">
        <div id="growth-chart" style="width:100%;height:400px;"></div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import * as echarts from 'echarts'

const selectedFry = ref('1')
let myChart = null

onMounted(() => {
  const chartDom = document.getElementById('growth-chart')
  myChart = echarts.init(chartDom)
  loadChart()
})

const loadChart = () => {
  const xData = [1,30,60,90,120,150,180]
  const lengthData = [5.2, 18.5, 36.8, 58.2, 79.5, 96.8, 112.3]
  const weightData = [1.2, 4.8, 12.5, 26.3, 48.6, 72.2, 98.8]

  myChart.setOption({
    tooltip: { trigger: 'axis' },
    legend: { data: ['体长(cm)', '体重(kg)'] },
    grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: {
      type: 'category',
      boundaryGap: false,
      data: xData.map(d => `${d}天`)
    },
    yAxis: [
      { type: 'value', name: '体长(cm)', position: 'left' },
      { type: 'value', name: '体重(kg)', position: 'right' }
    ],
    series: [
      {
        name: '体长(cm)',
        type: 'line',
        smooth: true,
        yAxisIndex: 0,
        data: lengthData,
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(24, 144, 255, 0.4)' },
            { offset: 1, color: 'rgba(24, 144, 255, 0.05)' }
          ])
        },
        lineStyle: { color: '#1890ff', width: 2 }
      },
      {
        name: '体重(kg)',
        type: 'line',
        smooth: true,
        yAxisIndex: 1,
        data: weightData,
        lineStyle: { color: '#52c41a', width: 2 }
      }
    ]
  })
}
</script>

<style scoped>
.growth-page .card {
  border-radius: 12px;
  border: none;
  background: rgba(255,255,255,0.9);
  backdrop-filter: blur(10px);
}
.card-header {
  font-size: 16px;
  font-weight: 600;
  color: #0f2c60;
}
.select-bar {
  margin-bottom: 20px;
}
</style>