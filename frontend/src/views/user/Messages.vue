<template>
  <div class="messages-page">
    <h2 style="margin-bottom:16px;">我的消息</h2>
    <el-card class="page-card" shadow="never">
      <div class="filter-row">
        <el-radio-group v-model="msgType" @change="loadMessages" size="default">
          <el-radio-button value="received">收到的</el-radio-button>
          <el-radio-button value="sent">发出的</el-radio-button>
        </el-radio-group>
        <el-button @click="handleReadAll" size="small" style="margin-left:auto;" v-if="msgType==='received'">全部已读</el-button>
      </div>
      <el-table :data="messages" v-loading="loading" stripe>
        <el-table-column label="状态" min-width="60" v-if="msgType==='received'">
          <template #default="{ row }">
            <el-badge is-dot :hidden="row.is_read === 1" />
          </template>
        </el-table-column>
        <el-table-column label="发送者" min-width="100" v-if="msgType==='received'">
          <template #default="{ row }">{{ row.from_username }}</template>
        </el-table-column>
        <el-table-column label="接收者" min-width="100" v-if="msgType==='sent'">
          <template #default="{ row }">{{ row.to_username }}</template>
        </el-table-column>
        <el-table-column prop="item_title" label="相关物品" min-width="150" show-overflow-tooltip />
        <el-table-column prop="content" label="消息内容" min-width="250" show-overflow-tooltip />
        <el-table-column prop="create_time" label="时间" min-width="160" />
        <el-table-column label="操作" min-width="120" fixed="right">
          <template #default="{ row }">
            <el-button v-if="msgType==='received' && !row.is_read" link type="primary" size="small" @click="handleRead(row.id)">标为已读</el-button>
            <el-button v-if="row.item_id" link type="primary" size="small" @click="$router.push(`/item/${row.item_id}`)">查看物品</el-button>
          </template>
        </el-table-column>
      </el-table>
      <div class="pagination-wrap">
        <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total"
          :page-sizes="[10,20]" layout="total, sizes, prev, pager, next" @current-change="loadMessages" @size-change="loadMessages" />
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getMyMessages, readMessage, readAllMessages } from '../../api'

const messages = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const msgType = ref('received')

const loadMessages = async () => {
  loading.value = true
  try {
    const res = await getMyMessages({ page: page.value, size: pageSize.value, type: msgType.value })
    messages.value = res.data.list
    total.value = res.data.total
  } catch (e) {}
  loading.value = false
}

const handleRead = async (id) => {
  try { await readMessage(id); loadMessages() } catch(e){}
}
const handleReadAll = async () => {
  try { await readAllMessages(); ElMessage.success('已全部标为已读'); loadMessages() } catch(e){}
}

onMounted(() => loadMessages())
</script>

<style scoped>
.filter-row { display: flex; align-items: center; margin-bottom: 16px; }
</style>
