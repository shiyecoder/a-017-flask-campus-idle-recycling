<template>
  <div class="storage-point-apply-page">
    <h2 style="margin-bottom:16px;">暂存点申请</h2>
    <el-row :gutter="20">
      <el-col :span="10">
        <el-card class="page-card" shadow="never">
          <template #header><span>提交申请</span></template>
          <el-form ref="formRef" :model="form" :rules="rules" label-width="90px">
            <el-form-item label="地点名称" prop="point_name">
              <el-input v-model="form.point_name" placeholder="如：图书馆一楼咨询台" maxlength="100" show-word-limit />
            </el-form-item>
            <el-form-item label="申请原因" prop="reason">
              <el-input v-model="form.reason" type="textarea" :rows="5" placeholder="请说明为什么该地点适合作为二手交易暂存点" maxlength="500" show-word-limit />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" :loading="submitting" @click="handleSubmit">提交申请</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      <el-col :span="14">
        <el-card class="page-card" shadow="never">
          <template #header><span>我的申请记录</span></template>
          <el-table :data="list" v-loading="loading" stripe>
            <el-table-column prop="point_name" label="地点名称" min-width="170" show-overflow-tooltip />
            <el-table-column prop="reason" label="申请原因" min-width="220" show-overflow-tooltip />
            <el-table-column label="状态" min-width="90">
              <template #default="{ row }">
                <el-tag :type="statusType(row.status)" size="small">{{ statusText(row.status) }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="review_remark" label="审核备注" min-width="160" show-overflow-tooltip />
            <el-table-column prop="create_time" label="申请时间" min-width="160" />
          </el-table>
          <div class="pagination-wrap">
            <el-pagination
              v-model:current-page="page"
              v-model:page-size="pageSize"
              :total="total"
              :page-sizes="[10,20]"
              layout="total, sizes, prev, pager, next"
              @current-change="loadData"
              @size-change="loadData"
            />
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { applyStoragePoint, getMyStoragePointApplications } from '../../api'

const formRef = ref(null)
const submitting = ref(false)
const form = ref({ point_name: '', reason: '' })
const rules = {
  point_name: [{ required: true, message: '请填写地点名称', trigger: 'blur' }],
  reason: [{ required: true, message: '请填写申请原因', trigger: 'blur' }]
}

const list = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)

const statusText = (status) => ({ pending: '待审核', approved: '已通过', rejected: '已驳回' }[status] || status)
const statusType = (status) => ({ pending: 'warning', approved: 'success', rejected: 'danger' }[status] || 'info')

const loadData = async () => {
  loading.value = true
  try {
    const res = await getMyStoragePointApplications({ page: page.value, size: pageSize.value })
    list.value = res.data.list
    total.value = res.data.total
  } catch (e) {}
  loading.value = false
}

const handleSubmit = async () => {
  if (!formRef.value) return
  await formRef.value.validate()
  submitting.value = true
  try {
    await applyStoragePoint({
      point_name: form.value.point_name.trim(),
      reason: form.value.reason.trim()
    })
    ElMessage.success('申请提交成功')
    form.value = { point_name: '', reason: '' }
    formRef.value.clearValidate()
    await loadData()
  } catch (e) {}
  submitting.value = false
}

onMounted(() => loadData())
</script>
