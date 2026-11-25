<template>
  <div>
    <el-card shadow="never" class="page-card">
      <template #header><span style="font-weight:600;">物品审核</span></template>
      <div class="filter-row" style="display:flex;gap:12px;margin-bottom:16px;">
        <el-input v-model="keyword" placeholder="搜索物品名称/发布者" clearable style="width:260px;" @keyup.enter="loadItems" />
        <el-select v-model="status" clearable placeholder="状态筛选" @change="loadItems" style="width:140px;">
          <el-option label="待审核" value="pending" />
          <el-option label="已通过" value="approved" />
          <el-option label="已拒绝" value="rejected" />
          <el-option label="已售出" value="sold" />
          <el-option label="已下架" value="off_shelf" />
        </el-select>
        <el-button type="primary" @click="loadItems">查询</el-button>
      </div>
      <el-table :data="items" v-loading="loading" stripe>
        <el-table-column label="图片" min-width="80">
          <template #default="{ row }">
            <el-image v-if="row.images && row.images.length" :src="getImageUrl(row.images[0])" style="width:50px;height:50px;border-radius:4px;" fit="cover" :preview-src-list="row.images.map(getImageUrl)" />
            <span v-else style="color:#c0c4cc">无图</span>
          </template>
        </el-table-column>
        <el-table-column prop="title" label="物品名称" min-width="150" show-overflow-tooltip />
        <el-table-column prop="category_name" label="分类" min-width="90" />
        <el-table-column label="价格" min-width="80"><template #default="{ row }">¥{{ row.price }}</template></el-table-column>
        <el-table-column prop="publisher_name" label="发布者" min-width="100" />
        <el-table-column prop="item_condition" label="新旧" min-width="90" />
        <el-table-column label="状态" min-width="90">
          <template #default="{ row }">
            <el-tag :type="statusType(row.status)" size="small">{{ statusText(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="create_time" label="发布时间" min-width="160" />
        <el-table-column label="操作" min-width="200" fixed="right">
          <template #default="{ row }">
            <el-button v-if="row.status==='pending'" link type="success" size="small" @click="handleAudit(row.id, 'approved')">通过</el-button>
            <el-button v-if="row.status==='pending'" link type="danger" size="small" @click="handleReject(row.id)">拒绝</el-button>
            <el-button v-if="row.status==='approved'" link type="warning" size="small" @click="handleOffShelf(row.id)">下架</el-button>
            <el-button link type="danger" size="small" @click="handleDelete(row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrap">
        <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total"
          :page-sizes="[10,20,50]" layout="total, sizes, prev, pager, next" @current-change="loadItems" @size-change="loadItems" />
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getAllItems, auditItem, offShelfItem, deleteItem } from '../../api'

const items = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const keyword = ref('')
const status = ref('')

const getImageUrl = (img) => img && !img.startsWith('http') && !img.startsWith('/api') ? `/api/uploads/${img}` : img
const statusText = (s) => ({ pending:'待审核', approved:'已通过', rejected:'已拒绝', sold:'已售出', off_shelf:'已下架' }[s] || s)
const statusType = (s) => ({ pending:'warning', approved:'success', rejected:'danger', sold:'info', off_shelf:'info' }[s] || '')

const loadItems = async () => {
  loading.value = true
  try {
    const res = await getAllItems({ page: page.value, size: pageSize.value, keyword: keyword.value, status: status.value })
    items.value = res.data.list
    total.value = res.data.total
  } catch (e) {}
  loading.value = false
}

const handleAudit = async (id, s) => {
  try {
    await auditItem(id, { status: s })
    ElMessage.success('审核通过')
    loadItems()
  } catch(e){}
}

const handleReject = async (id) => {
  const { value } = await ElMessageBox.prompt('请输入拒绝原因', '拒绝审核', { inputPlaceholder: '输入原因...' })
  try {
    await auditItem(id, { status: 'rejected', reject_reason: value })
    ElMessage.success('已拒绝')
    loadItems()
  } catch(e){}
}

const handleOffShelf = async (id) => {
  const { value } = await ElMessageBox.prompt('请输入下架原因', '下架物品', { inputPlaceholder: '输入原因...' })
  try {
    await offShelfItem(id, { reason: value })
    ElMessage.success('已下架')
    loadItems()
  } catch(e){}
}

const handleDelete = async (id) => {
  await ElMessageBox.confirm('确认删除该物品？此操作不可恢复', '警告', { type: 'warning' })
  try {
    await deleteItem(id)
    ElMessage.success('已删除')
    loadItems()
  } catch(e){}
}

onMounted(() => loadItems())
</script>
