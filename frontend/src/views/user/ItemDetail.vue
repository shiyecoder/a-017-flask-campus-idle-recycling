<template>
  <div class="item-detail-page" v-loading="loading">
    <el-page-header @back="$router.back()" title="返回" :content="item.title" style="margin-bottom:20px;" />
    <div class="detail-content" v-if="item.id">
      <div class="detail-left">
        <!-- 图片展示 -->
        <div class="image-area">
          <div class="main-image">
            <img v-if="currentImage" :src="getImageUrl(currentImage)" :alt="item.title" />
            <div v-else class="no-img"><el-icon :size="64"><Picture /></el-icon></div>
          </div>
          <div class="image-thumbs" v-if="item.images && item.images.length > 1">
            <div class="thumb" :class="{ active: currentImage === img }" v-for="(img, idx) in item.images" :key="idx" @click="currentImage = img">
              <img :src="getImageUrl(img)" />
            </div>
          </div>
        </div>
        <!-- 留言区 -->
        <div class="message-section">
          <h3>物品留言 ({{ messages.length }})</h3>
          <div class="message-list">
            <div class="msg-item" v-for="msg in messages" :key="msg.id">
              <el-avatar :size="32" :src="msg.from_avatar ? getImageUrl(msg.from_avatar) : ''" icon="User" />
              <div class="msg-body">
                <div class="msg-header">
                  <span class="msg-name">{{ msg.from_username }}</span>
                  <span class="msg-time">{{ msg.create_time }}</span>
                </div>
                <p class="msg-content">{{ msg.content }}</p>
              </div>
            </div>
            <el-empty v-if="messages.length === 0" description="暂无留言" :image-size="60" />
          </div>
          <div class="send-msg" v-if="isLoggedIn">
            <el-input v-model="msgContent" placeholder="写下你的留言..." type="textarea" :rows="2" resize="none" />
            <el-button type="primary" @click="handleSendMsg" :disabled="!msgContent.trim()">发送留言</el-button>
          </div>
        </div>
      </div>
      <div class="detail-right">
        <el-card class="info-card" shadow="never">
          <h2 class="detail-title">{{ item.title }}</h2>
          <div class="price-row">
            <span class="cur-price">¥{{ item.price }}</span>
            <span class="ori-price" v-if="item.original_price">原价 ¥{{ item.original_price }}</span>
          </div>
          <el-divider />
          <div class="info-rows">
            <div class="info-row"><span class="label">分类</span><span>{{ item.category_name }}</span></div>
            <div class="info-row"><span class="label">新旧程度</span><el-tag size="small">{{ item.item_condition }}</el-tag></div>
            <div class="info-row"><span class="label">交易方式</span><span>{{ item.trade_method }}</span></div>
            <div class="info-row"><span class="label">交易地点</span><span>{{ item.location || '待协商' }}</span></div>
            <div class="info-row"><span class="label">浏览次数</span><span>{{ item.view_count }} 次</span></div>
            <div class="info-row"><span class="label">发布时间</span><span>{{ item.create_time }}</span></div>
          </div>
          <el-divider />
          <div class="desc-area">
            <h4>物品描述</h4>
            <p>{{ item.description || '暂无描述' }}</p>
          </div>
          <el-divider />
          <div class="publisher-info">
            <h4>发布者信息</h4>
            <div class="pub-row">
              <el-avatar :size="40" :src="item.publisher_avatar ? getImageUrl(item.publisher_avatar) : ''" icon="User" />
              <div>
                <div class="pub-name">{{ item.publisher_real_name || item.publisher_name }}</div>
                <div class="pub-contact" v-if="item.publisher_phone">联系方式：{{ item.publisher_phone }}</div>
                <div class="pub-dorm" v-if="item.publisher_dormitory">宿舍：{{ item.publisher_dormitory }}</div>
              </div>
            </div>
          </div>
          <div class="action-btns" v-if="isLoggedIn">
            <el-button type="primary" size="large" @click="handleTrade" :disabled="item.user_id === userStore.user.id">
              <el-icon><ShoppingCart /></el-icon> 我想要
            </el-button>
            <el-button size="large" @click="handleFavorite" :type="item.is_favorited ? 'warning' : 'default'">
              <el-icon><Star /></el-icon> {{ item.is_favorited ? '已收藏' : '收藏' }}
            </el-button>
          </div>
        </el-card>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getItemDetail, getItemMessages, sendMessage, createTrade, toggleFavorite } from '../../api'
import { useUserStore } from '../../store'

const route = useRoute()
const userStore = useUserStore()
const isLoggedIn = userStore.isLoggedIn

const loading = ref(false)
const item = ref({})
const currentImage = ref('')
const messages = ref([])
const msgContent = ref('')

const getImageUrl = (img) => {
  if (!img) return ''
  if (img.startsWith('http') || img.startsWith('/api')) return img
  return `/api/uploads/${img}`
}

const loadDetail = async () => {
  loading.value = true
  try {
    const res = await getItemDetail(route.params.id)
    item.value = res.data
    if (res.data.images && res.data.images.length > 0) {
      currentImage.value = res.data.images[0]
    }
  } catch (e) {}
  loading.value = false
}

const loadMessages = async () => {
  if (!isLoggedIn) return
  try {
    const res = await getItemMessages(route.params.id)
    messages.value = res.data
  } catch (e) {}
}

const handleSendMsg = async () => {
  if (!msgContent.value.trim()) return
  try {
    await sendMessage({
      item_id: item.value.id,
      to_user_id: item.value.user_id,
      content: msgContent.value.trim()
    })
    ElMessage.success('留言发送成功')
    msgContent.value = ''
    loadMessages()
  } catch (e) {}
}

const handleTrade = async () => {
  try {
    await ElMessageBox.confirm('确认向卖家发起交易申请？', '发起交易', { type: 'info' })
    const remark = await ElMessageBox.prompt('请输入备注信息（可选）', '交易备注', {
      inputPlaceholder: '如：想买这个物品，方便什么时候交易？',
      confirmButtonText: '提交申请',
      showCancelButton: true
    }).catch(() => ({ value: '' }))
    await createTrade({ item_id: item.value.id, remark: remark.value || '' })
    ElMessage.success('交易申请已发送')
  } catch (e) {}
}

const handleFavorite = async () => {
  try {
    const res = await toggleFavorite({ item_id: item.value.id })
    item.value.is_favorited = res.data.is_favorited
    ElMessage.success(res.msg)
  } catch (e) {}
}

onMounted(() => {
  loadDetail()
  loadMessages()
})
</script>

<style scoped>
.detail-content {
  display: flex;
  gap: 24px;
}
.detail-left {
  flex: 1;
}
.detail-right {
  width: 380px;
  flex-shrink: 0;
}
.main-image {
  width: 100%;
  height: 400px;
  background: #f5f5f5;
  border-radius: 10px;
  overflow: hidden;
}
.main-image img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}
.main-image .no-img {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #c0c4cc;
}
.image-thumbs {
  display: flex;
  gap: 8px;
  margin-top: 12px;
}
.thumb {
  width: 64px;
  height: 64px;
  border-radius: 6px;
  overflow: hidden;
  cursor: pointer;
  border: 2px solid transparent;
}
.thumb.active {
  border-color: #2F54EB;
}
.thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.info-card {
  border-radius: 10px;
  position: sticky;
  top: 80px;
}
.detail-title {
  font-size: 20px;
  color: #1a1a1a;
  line-height: 1.4;
}
.price-row {
  display: flex;
  align-items: baseline;
  gap: 12px;
  margin-top: 12px;
}
.cur-price {
  font-size: 28px;
  font-weight: 700;
  color: #f5222d;
}
.ori-price {
  font-size: 14px;
  color: #c0c4cc;
  text-decoration: line-through;
}
.info-rows {
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.info-row {
  display: flex;
  justify-content: space-between;
  font-size: 14px;
}
.info-row .label {
  color: #909399;
}
.desc-area h4, .publisher-info h4 {
  font-size: 15px;
  margin-bottom: 10px;
  color: #303133;
}
.desc-area p {
  font-size: 14px;
  color: #606266;
  line-height: 1.6;
}
.pub-row {
  display: flex;
  gap: 12px;
  align-items: center;
}
.pub-name {
  font-weight: 500;
  font-size: 14px;
}
.pub-contact, .pub-dorm {
  font-size: 13px;
  color: #909399;
  margin-top: 2px;
}
.action-btns {
  display: flex;
  gap: 12px;
  margin-top: 20px;
}
.action-btns .el-button {
  flex: 1;
}
.message-section {
  margin-top: 24px;
  background: #fff;
  border-radius: 10px;
  padding: 20px;
}
.message-section h3 {
  font-size: 16px;
  margin-bottom: 16px;
}
.message-list {
  max-height: 400px;
  overflow-y: auto;
}
.msg-item {
  display: flex;
  gap: 10px;
  padding: 12px 0;
  border-bottom: 1px solid #f5f5f5;
}
.msg-body {
  flex: 1;
}
.msg-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 4px;
}
.msg-name {
  font-weight: 500;
  font-size: 13px;
}
.msg-time {
  font-size: 12px;
  color: #c0c4cc;
}
.msg-content {
  font-size: 14px;
  color: #606266;
  line-height: 1.5;
}
.send-msg {
  margin-top: 16px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  align-items: flex-end;
}
.send-msg .el-input {
  width: 100%;
}
</style>
