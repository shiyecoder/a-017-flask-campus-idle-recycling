<template>
  <div>
    <el-card shadow="never" class="page-card">
      <template #header><span style="font-weight:600;">用户管理</span></template>
      <div class="filter-row" style="display:flex;gap:12px;margin-bottom:16px;">
        <el-input v-model="keyword" placeholder="搜索用户名/姓名/手机号/学号" clearable style="width:300px;" @keyup.enter="loadUsers" />
        <el-select v-model="role" clearable placeholder="角色筛选" @change="loadUsers" style="width:140px;">
          <el-option label="普通用户" value="user" /><el-option label="管理员" value="admin" />
        </el-select>
        <el-button type="primary" @click="loadUsers">查询</el-button>
      </div>
      <el-table :data="users" v-loading="loading" stripe>
        <el-table-column prop="id" label="ID" min-width="60" />
        <el-table-column prop="username" label="用户名" min-width="100" />
        <el-table-column prop="real_name" label="姓名" min-width="80" />
        <el-table-column prop="phone" label="手机号" min-width="120" />
        <el-table-column prop="student_id" label="学号" min-width="120" />
        <el-table-column prop="dormitory" label="宿舍" min-width="120" />
        <el-table-column label="角色" min-width="80">
          <template #default="{ row }">
            <el-tag :type="row.role==='admin' ? 'danger' : ''" size="small">{{ row.role==='admin'?'管理员':'用户' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="状态" min-width="80">
          <template #default="{ row }">
            <el-tag :type="row.status===1 ? 'success' : 'info'" size="small">{{ row.status===1?'启用':'禁用' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="create_time" label="注册时间" min-width="160" />
        <el-table-column label="操作" min-width="120" fixed="right">
          <template #default="{ row }">
            <el-button v-if="row.role!=='admin'" link :type="row.status===1 ? 'danger' : 'success'" size="small"
              @click="handleToggle(row)">{{ row.status===1?'禁用':'启用' }}</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrap">
        <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total"
          :page-sizes="[10,20,50]" layout="total, sizes, prev, pager, next" @current-change="loadUsers" @size-change="loadUsers" />
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getUserList, changeUserStatus } from '../../api'

const users = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const keyword = ref('')
const role = ref('')

const loadUsers = async () => {
  loading.value = true
  try {
    const res = await getUserList({ page: page.value, size: pageSize.value, keyword: keyword.value, role: role.value })
    users.value = res.data.list
    total.value = res.data.total
  } catch (e) {}
  loading.value = false
}

const handleToggle = async (row) => {
  const newStatus = row.status === 1 ? 0 : 1
  const action = newStatus === 0 ? '禁用' : '启用'
  await ElMessageBox.confirm(`确认${action}用户 ${row.username}？`, '提示', { type: 'warning' })
  try {
    await changeUserStatus({ user_id: row.id, status: newStatus })
    ElMessage.success(`已${action}`)
    loadUsers()
  } catch(e){}
}

onMounted(() => loadUsers())
</script>
