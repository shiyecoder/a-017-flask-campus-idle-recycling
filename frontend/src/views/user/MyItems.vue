<template>
  <div class="my-items-page">
    <div class="page-header">
      <h2>我的物品</h2>
      <el-button type="primary" @click="$router.push('/publish')"><el-icon><Plus /></el-icon> 发布物品</el-button>
    </div>
    <el-card class="page-card" shadow="never">
      <div class="filter-row">
        <el-radio-group v-model="status" @change="loadItems" size="default">
          <el-radio-button value="">全部</el-radio-button>
          <el-radio-button value="pending">待审核</el-radio-button>
          <el-radio-button value="approved">已通过</el-radio-button>
          <el-radio-button value="rejected">已拒绝</el-radio-button>
          <el-radio-button value="sold">已售出</el-radio-button>
          <el-radio-button value="off_shelf">已下架</el-radio-button>
        </el-radio-group>
      </div>
      <el-table :data="items" v-loading="loading" stripe>
        <el-table-column label="图片" min-width="80">
          <template #default="{ row }">
            <el-image v-if="row.images && row.images.length" :src="getImageUrl(row.images[0])" style="width:50px;height:50px;border-radius:6px;" fit="cover" />
            <span v-else style="color:#c0c4cc">无图</span>
          </template>
        </el-table-column>
        <el-table-column prop="title" label="物品名称" min-width="150" show-overflow-tooltip />
        <el-table-column prop="category_name" label="分类" min-width="100" />
        <el-table-column label="价格" min-width="80">
          <template #default="{ row }">¥{{ row.price }}</template>
        </el-table-column>
        <el-table-column prop="item_condition" label="新旧程度" min-width="100" />
        <el-table-column label="状态" min-width="90">
          <template #default="{ row }">
            <el-tag :type="statusType(row.status)" size="small">{{ statusText(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="view_count" label="浏览" min-width="70" />
        <el-table-column prop="create_time" label="发布时间" min-width="160" />
        <el-table-column label="操作" min-width="150" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" size="small" @click="$router.push(`/item/${row.id}`)">查看</el-button>
            <el-button link type="primary" size="small" @click="$router.push(`/edit/${row.id}`)" v-if="row.status !== 'sold'">编辑</el-button>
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
import { getMyItems, deleteItem } from '../../api'

const items = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const status = ref('')

const getImageUrl = (img) => img && !img.startsWith('http') && !img.startsWith('/api') ? `/api/uploads/${img}` : img

const statusText = (s) => ({ pending:'待审核', approved:'已通过', rejected:'已拒绝', sold:'已售出', off_shelf:'已下架' }[s] || s)
const statusType = (s) => ({ pending:'warning', approved:'success', rejected:'danger', sold:'info', off_shelf:'info' }[s] || '')

const loadItems = async () => {
  loading.value = true
  try {
    const res = await getMyItems({ page: page.value, size: pageSize.value, status: status.value })
    items.value = res.data.list
    total.value = res.data.total
  } catch (e) {}
  loading.value = false
}

const handleDelete = async (id) => {
  await ElMessageBox.confirm('确认删除该物品？', '提示', { type: 'warning' })
  try {
    await deleteItem(id)
    ElMessage.success('删除成功')
    loadItems()
  } catch (e) {}
}

onMounted(() => loadItems())
</script>

<style scoped>
.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
}
.page-header h2 { font-size: 20px; }
.filter-row { margin-bottom: 16px; }
</style>
