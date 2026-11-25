<template>
  <div class="my-trades-page">
    <h2 style="margin-bottom:16px;">我的交易</h2>
    <el-card class="page-card" shadow="never">
      <div class="filter-row">
        <el-radio-group v-model="tradeType" @change="loadTrades" size="default">
          <el-radio-button value="">全部</el-radio-button>
          <el-radio-button value="buy">我买的</el-radio-button>
          <el-radio-button value="sell">我卖的</el-radio-button>
        </el-radio-group>
        <el-select v-model="tradeStatus" @change="loadTrades" placeholder="全部状态" clearable style="width:140px;margin-left:12px;">
          <el-option label="待确认" value="pending" />
          <el-option label="已接受" value="accepted" />
          <el-option label="已完成" value="completed" />
          <el-option label="已取消" value="cancelled" />
        </el-select>
      </div>
      <el-table :data="trades" v-loading="loading" stripe>
        <el-table-column label="物品" min-width="180">
          <template #default="{ row }">
            <div style="display:flex;align-items:center;gap:8px;">
              <el-image v-if="row.item_images && row.item_images.length" :src="getImageUrl(row.item_images[0])" style="width:40px;height:40px;border-radius:4px;" fit="cover" />
              <span>{{ row.item_title }}</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column label="价格" min-width="80">
          <template #default="{ row }">¥{{ row.price }}</template>
        </el-table-column>
        <el-table-column prop="buyer_name" label="买家" min-width="100" />
        <el-table-column prop="seller_name" label="卖家" min-width="100" />
        <el-table-column label="状态" min-width="90">
          <template #default="{ row }">
            <el-tag :type="tradeStatusType(row.status)" size="small">{{ tradeStatusText(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="remark" label="备注" min-width="150" show-overflow-tooltip />
        <el-table-column prop="create_time" label="创建时间" min-width="160" />
        <el-table-column label="操作" min-width="180" fixed="right">
          <template #default="{ row }">
            <el-button v-if="row.status === 'pending' && row.seller_id === userId" link type="success" size="small" @click="handleAccept(row.id)">接受</el-button>
            <el-button v-if="row.status === 'accepted'" link type="primary" size="small" @click="handleComplete(row.id)">完成</el-button>
            <el-button v-if="row.status === 'pending' || row.status === 'accepted'" link type="danger" size="small" @click="handleCancel(row.id)">取消</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrap">
        <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total"
          :page-sizes="[10,20]" layout="total, sizes, prev, pager, next" @current-change="loadTrades" @size-change="loadTrades" />
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getMyTrades, acceptTrade, completeTrade, cancelTrade } from '../../api'
import { useUserStore } from '../../store'

const userStore = useUserStore()
const userId = userStore.user.id
const trades = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const tradeType = ref('')
const tradeStatus = ref('')

const getImageUrl = (img) => img && !img.startsWith('http') && !img.startsWith('/api') ? `/api/uploads/${img}` : img
const tradeStatusText = (s) => ({ pending:'待确认', accepted:'已接受', completed:'已完成', cancelled:'已取消' }[s] || s)
const tradeStatusType = (s) => ({ pending:'warning', accepted:'', completed:'success', cancelled:'info' }[s] || '')

const loadTrades = async () => {
  loading.value = true
  try {
    const res = await getMyTrades({ page: page.value, size: pageSize.value, type: tradeType.value, status: tradeStatus.value })
    trades.value = res.data.list
    total.value = res.data.total
  } catch (e) {}
  loading.value = false
}

const handleAccept = async (id) => {
  await ElMessageBox.confirm('确认接受该交易？', '提示')
  try { await acceptTrade(id); ElMessage.success('已接受'); loadTrades() } catch(e){}
}
const handleComplete = async (id) => {
  await ElMessageBox.confirm('确认交易已完成？', '提示')
  try { await completeTrade(id); ElMessage.success('交易完成'); loadTrades() } catch(e){}
}
const handleCancel = async (id) => {
  await ElMessageBox.confirm('确认取消该交易？', '提示', { type: 'warning' })
  try { await cancelTrade(id); ElMessage.success('已取消'); loadTrades() } catch(e){}
}

onMounted(() => loadTrades())
</script>

<style scoped>
.filter-row { display: flex; align-items: center; margin-bottom: 16px; }
</style>
