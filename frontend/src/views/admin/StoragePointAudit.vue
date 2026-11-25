<template>
  <div>
    <el-card shadow="never" class="page-card">
      <template #header><span style="font-weight:600;">暂存点审核</span></template>
      <div style="display:flex;gap:12px;margin-bottom:16px;">
        <el-input v-model="keyword" placeholder="搜索地点/原因/申请人" clearable style="width:260px;" @keyup.enter="loadData" />
        <el-select v-model="status" clearable placeholder="状态" style="width:140px;" @change="loadData">
          <el-option label="待审核" value="pending" />
          <el-option label="已通过" value="approved" />
          <el-option label="已驳回" value="rejected" />
        </el-select>
        <el-button type="primary" @click="loadData">查询</el-button>
      </div>
      <el-table :data="list" v-loading="loading" stripe>
        <el-table-column prop="point_name" label="地点名称" min-width="180" show-overflow-tooltip />
        <el-table-column prop="reason" label="申请原因" min-width="240" show-overflow-tooltip />
        <el-table-column label="申请人" min-width="120">
          <template #default="{ row }">{{ row.applicant_real_name || row.applicant_name }}</template>
        </el-table-column>
        <el-table-column label="状态" min-width="90">
          <template #default="{ row }">
            <el-tag :type="statusType(row.status)" size="small">{{ statusText(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="review_remark" label="审核备注" min-width="160" show-overflow-tooltip />
        <el-table-column prop="create_time" label="申请时间" min-width="160" />
        <el-table-column label="操作" min-width="140" fixed="right">
          <template #default="{ row }">
            <el-button v-if="row.status === 'pending'" link type="success" size="small" @click="handleReview(row, 'approved')">通过</el-button>
            <el-button v-if="row.status === 'pending'" link type="danger" size="small" @click="handleReview(row, 'rejected')">驳回</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrap">
        <el-pagination
          v-model:current-page="page"
          v-model:page-size="pageSize"
          :total="total"
          :page-sizes="[10,20,50]"
          layout="total, sizes, prev, pager, next"
          @current-change="loadData"
          @size-change="loadData"
        />
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getStoragePointApplications, reviewStoragePointApplication } from '../../api'

const list = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const keyword = ref('')
const status = ref('')

const statusText = (s) => ({ pending: '待审核', approved: '已通过', rejected: '已驳回' }[s] || s)
const statusType = (s) => ({ pending: 'warning', approved: 'success', rejected: 'danger' }[s] || 'info')

const loadData = async () => {
  loading.value = true
  try {
    const res = await getStoragePointApplications({
      page: page.value,
      size: pageSize.value,
      keyword: keyword.value,
      status: status.value
    })
    list.value = res.data.list
    total.value = res.data.total
  } catch (e) {}
  loading.value = false
}

const handleReview = async (row, reviewStatus) => {
  const actionText = reviewStatus === 'approved' ? '通过' : '驳回'
  const result = await ElMessageBox.prompt(`请输入${actionText}备注（可选）`, `${actionText}申请`, {
    inputPlaceholder: '例如：地点人流充足，便于管理',
    confirmButtonText: '确认',
    showCancelButton: true
  }).catch(() => null)
  if (result === null) return

  try {
    await reviewStoragePointApplication(row.id, {
      status: reviewStatus,
      review_remark: (result.value || '').trim()
    })
    ElMessage.success(`已${actionText}`)
    loadData()
  } catch (e) {}
}

onMounted(() => loadData())
</script>
