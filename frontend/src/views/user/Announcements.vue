<template>
  <div class="announcements-page">
    <h2 style="margin-bottom:16px;">平台公告</h2>
    <div class="ann-list" v-loading="loading">
      <el-card class="ann-card page-card" v-for="ann in announcements" :key="ann.id" shadow="never">
        <div class="ann-header">
          <h3>{{ ann.title }}</h3>
          <span class="ann-time">{{ ann.create_time }}</span>
        </div>
        <div class="ann-content">{{ ann.content }}</div>
        <div class="ann-footer">
          <span>发布者：{{ ann.admin_name }}</span>
        </div>
      </el-card>
      <el-empty v-if="!loading && announcements.length === 0" description="暂无公告" />
    </div>
    <div class="pagination-wrap" v-if="total > 0">
      <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total"
        layout="total, prev, pager, next" @current-change="loadAnnouncements" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getPublicAnnouncements } from '../../api'

const announcements = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)

const loadAnnouncements = async () => {
  loading.value = true
  try {
    const res = await getPublicAnnouncements({ page: page.value, size: pageSize.value })
    announcements.value = res.data.list
    total.value = res.data.total
  } catch (e) {}
  loading.value = false
}

onMounted(() => loadAnnouncements())
</script>

<style scoped>
.ann-list { display: flex; flex-direction: column; gap: 16px; }
.ann-card { border-radius: 10px; }
.ann-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px; }
.ann-header h3 { font-size: 17px; color: #303133; }
.ann-time { font-size: 13px; color: #909399; }
.ann-content { font-size: 14px; color: #606266; line-height: 1.8; white-space: pre-wrap; }
.ann-footer { margin-top: 12px; font-size: 13px; color: #909399; }
</style>
