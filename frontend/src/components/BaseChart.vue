<template>
  <div ref="chartRef" class="base-chart"></div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import * as echarts from 'echarts'

const props = defineProps({
  option: {
    type: Object,
    required: true
  },
  width: {
    type: String,
    default: '100%'
  },
  height: {
    type: String,
    default: '300px'
  }
})

const chartRef = ref(null)
let chart = null

onMounted(() => {
  chart = echarts.init(chartRef.value)
  chart.setOption(props.option)
  window.addEventListener('resize', () => {
    chart && chart.resize()
  })
})

watch(() => props.option, (newOption) => {
  chart && chart.setOption(newOption)
}, { deep: true })
</script>

<style scoped>
.base-chart {
  width: v-bind('width');
  height: v-bind('height');
}
</style>