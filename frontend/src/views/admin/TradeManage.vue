<template>
  <div>
    <el-card shadow="never" class="page-card">
      <template #header><span style="font-weight:600;">交易管理</span></template>
      <div class="filter-row" style="display:flex;gap:12px;margin-bottom:16px;">
        <el-input v-model="keyword" placeholder="搜索物品名称/用户" clearable style="width:240px;" @keyup.enter="loadData" />
        <el-select v-model="status" clearable placeholder="状态" @change="loadData" style="width:140px;">
          <el-option label="待确认" value="pending" />
          <el-option label="已接受" value="accepted" />
          <el-option label="已完成" value="completed" />
          <el-option label="已取消" value="cancelled" />
        </el-select>
        <el-button type="primary" @click="loadData">查询</el-button>
      </div>
      <el-table :data="trades" v-loading="loading" stripe>
        <el-table-column prop="id" label="ID" min-width="60" />
        <el-table-column prop="item_title" label="物品名称" min-width="150" show-overflow-tooltip />
        <el-table-column label="交易价格" min-width="90"><template #default="{ row }">¥{{ row.price }}</template></el-table-column>
        <el-table-column prop="buyer_name" label="买家" min-width="100" />
        <el-table-column prop="seller_name" label="卖家" min-width="100" />
        <el-table-column label="状态" min-width="90">
          <template #default="{ row }">
            <el-tag :type="tagType(row.status)" size="small">{{ tagText(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="create_time" label="创建时间" min-width="160" />
        <el-table-column prop="update_time" label="更新时间" min-width="160" />
      </el-table>
      <div class="pagination-wrap">
        <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total"
          :page-sizes="[10,20,50]" layout="total, sizes, prev, pager, next" @current-change="loadData" @size-change="loadData" />
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getAllTrades } from '../../api'

const trades = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const keyword = ref('')
const status = ref('')

const tagText = (s) => ({ pending:'待确认', accepted:'已接受', completed:'已完成', cancelled:'已取消' }[s] || s)
const tagType = (s) => ({ pending:'warning', accepted:'', completed:'success', cancelled:'info' }[s] || '')

const loadData = async () => {
  loading.value = true
  try {
    const res = await getAllTrades({ page: page.value, size: pageSize.value, keyword: keyword.value, status: status.value })
    trades.value = res.data.list
    total.value = res.data.total
  } catch (e) {}
  loading.value = false
}

onMounted(() => loadData())
</script>
