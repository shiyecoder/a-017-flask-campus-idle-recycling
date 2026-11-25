<template>
  <div class="dashboard-page">
    <!-- 概览卡片 -->
    <el-row :gutter="16" class="stat-cards">
      <el-col :span="6" v-for="card in statCards" :key="card.label">
        <el-card shadow="never" class="stat-card" :style="{ borderTop: `3px solid ${card.color}` }">
          <div class="stat-icon" :style="{ background: card.color + '15', color: card.color }">
            <el-icon :size="24"><component :is="card.icon" /></el-icon>
          </div>
          <div class="stat-info">
            <div class="stat-num">{{ card.value }}</div>
            <div class="stat-label">{{ card.label }}</div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 图表第一行 -->
    <el-row :gutter="16" style="margin-top:16px;">
      <el-col :span="16">
        <el-card shadow="never" class="chart-card">
          <template #header><span>用户注册趋势（近30天）</span></template>
          <div ref="userTrendRef" class="chart-box"></div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="never" class="chart-card">
          <template #header><span>物品分类分布</span></template>
          <div ref="categoryPieRef" class="chart-box"></div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 图表第二行 -->
    <el-row :gutter="16" style="margin-top:16px;">
      <el-col :span="8">
        <el-card shadow="never" class="chart-card">
          <template #header><span>物品状态分布</span></template>
          <div ref="itemStatusRef" class="chart-box"></div>
        </el-card>
      </el-col>
      <el-col :span="16">
        <el-card shadow="never" class="chart-card">
          <template #header><span>近7天新增物品趋势</span></template>
          <div ref="itemTrendRef" class="chart-box"></div>
        </el-card>
      </el-col>
    </el-row>

    <!-- 图表第三行 -->
    <el-row :gutter="16" style="margin-top:16px;">
      <el-col :span="12">
        <el-card shadow="never" class="chart-card">
          <template #header><span>近7天交易完成数</span></template>
          <div ref="tradeDailyRef" class="chart-box"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card shadow="never" class="chart-card">
          <template #header><span>热门分类交易排行</span></template>
          <div ref="categoryTradeRef" class="chart-box"></div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount, nextTick, computed } from 'vue'
import * as echarts from 'echarts'
import { getOverview, getUserTrend, getCategoryDistribution, getTradeDaily, getItemStatus, getItemTrend, getCategoryTrade } from '../../api'

const overview = ref({})
const userTrendRef = ref(null)
const categoryPieRef = ref(null)
const itemStatusRef = ref(null)
const itemTrendRef = ref(null)
const tradeDailyRef = ref(null)
const categoryTradeRef = ref(null)
const charts = []

const statCards = computed(() => [
  { label: '总用户数', value: overview.value.total_users || 0, icon: 'User', color: '#2F54EB' },
  { label: '总物品数', value: overview.value.total_items || 0, icon: 'Goods', color: '#52c41a' },
  { label: '完成交易', value: overview.value.completed_trades || 0, icon: 'Check', color: '#1890ff' },
  { label: '待审核', value: overview.value.pending_items || 0, icon: 'Clock', color: '#faad14' }
])

const initChart = (dom, option) => {
  const chart = echarts.init(dom)
  chart.setOption(option)
  charts.push(chart)
  return chart
}

const loadData = async () => {
  try {
    const [res0, res1, res2, res3, res4, res5, res6] = await Promise.all([
      getOverview(), getUserTrend(), getCategoryDistribution(),
      getTradeDaily(), getItemStatus(), getItemTrend(), getCategoryTrade()
    ])
    overview.value = res0.data

    await nextTick()

    // 用户注册趋势 - 折线图
    initChart(userTrendRef.value, {
      tooltip: { trigger: 'axis' },
      grid: { left: 40, right: 20, top: 20, bottom: 30 },
      xAxis: { type: 'category', data: res1.data.map(d => d.date), axisLabel: { fontSize: 11 } },
      yAxis: { type: 'value', minInterval: 1 },
      series: [{ type: 'line', data: res1.data.map(d => d.count), smooth: true, areaStyle: { color: 'rgba(47,84,235,0.1)' }, lineStyle: { color: '#2F54EB' }, itemStyle: { color: '#2F54EB' } }]
    })

    // 分类分布 - 饼图
    initChart(categoryPieRef.value, {
      tooltip: { trigger: 'item' },
      legend: { bottom: 0, textStyle: { fontSize: 11 } },
      color: ['#2F54EB', '#52c41a', '#1890ff', '#36cfc9', '#597EF7', '#85a5ff', '#adc6ff'],
      series: [{ type: 'pie', radius: ['40%', '65%'], center: ['50%', '45%'], data: res2.data.map(d => ({ name: d.name, value: d.count })), label: { fontSize: 11 } }]
    })

    // 物品状态 - 饼图
    initChart(itemStatusRef.value, {
      tooltip: { trigger: 'item' },
      legend: { bottom: 0, textStyle: { fontSize: 11 } },
      color: ['#faad14', '#52c41a', '#f5222d', '#1890ff', '#909399'],
      series: [{ type: 'pie', radius: ['40%', '65%'], center: ['50%', '45%'], data: res4.data.map(d => ({ name: d.label, value: d.count })), label: { fontSize: 11 } }]
    })

    // 近7天新增物品 - 折线图
    initChart(itemTrendRef.value, {
      tooltip: { trigger: 'axis' },
      grid: { left: 40, right: 20, top: 20, bottom: 30 },
      xAxis: { type: 'category', data: res5.data.map(d => d.date), axisLabel: { fontSize: 11 } },
      yAxis: { type: 'value', minInterval: 1 },
      series: [{ type: 'line', data: res5.data.map(d => d.count), smooth: true, areaStyle: { color: 'rgba(82,196,26,0.1)' }, lineStyle: { color: '#52c41a' }, itemStyle: { color: '#52c41a' } }]
    })

    // 交易完成数 - 柱状图
    initChart(tradeDailyRef.value, {
      tooltip: { trigger: 'axis' },
      grid: { left: 40, right: 20, top: 20, bottom: 30 },
      xAxis: { type: 'category', data: res3.data.map(d => d.date), axisLabel: { fontSize: 11 } },
      yAxis: { type: 'value', minInterval: 1 },
      series: [{ type: 'bar', data: res3.data.map(d => d.count), barWidth: 30, itemStyle: { color: '#1890ff', borderRadius: [4, 4, 0, 0] } }]
    })

    // 分类交易排行 - 柱状图
    initChart(categoryTradeRef.value, {
      tooltip: { trigger: 'axis' },
      grid: { left: 80, right: 20, top: 20, bottom: 10 },
      xAxis: { type: 'value', minInterval: 1 },
      yAxis: { type: 'category', data: res6.data.map(d => d.name).reverse(), axisLabel: { fontSize: 11 } },
      series: [{ type: 'bar', data: res6.data.map(d => d.count).reverse(), barWidth: 20, itemStyle: { color: '#2F54EB', borderRadius: [0, 4, 4, 0] } }]
    })
  } catch (e) {
    console.error('Dashboard load error:', e)
  }
}

onMounted(() => {
  loadData()
  window.addEventListener('resize', () => charts.forEach(c => c.resize()))
})

onBeforeUnmount(() => {
  charts.forEach(c => c.dispose())
  window.removeEventListener('resize', () => charts.forEach(c => c.resize()))
})
</script>

<style scoped>
.stat-cards .el-col { margin-bottom: 0; }
.stat-card {
  border-radius: 8px;
  display: flex;
  align-items: center;
}
.stat-card :deep(.el-card__body) {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 20px;
}
.stat-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}
.stat-num {
  font-size: 28px;
  font-weight: 700;
  color: #1a1a1a;
}
.stat-label {
  font-size: 13px;
  color: #909399;
  margin-top: 2px;
}
.chart-card {
  border-radius: 8px;
}
.chart-box {
  height: 280px;
}
</style>
