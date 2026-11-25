<template>
  <div class="my-favorites-page">
    <h2 style="margin-bottom:16px;">我的收藏</h2>
    <el-card class="page-card" shadow="never">
      <div class="fav-grid" v-loading="loading">
        <div class="fav-card" v-for="item in items" :key="item.fav_id">
          <div class="fav-img" @click="$router.push(`/item/${item.id}`)">
            <img v-if="item.images && item.images.length" :src="getImageUrl(item.images[0])" />
            <div v-else class="no-img"><el-icon :size="32"><Picture /></el-icon></div>
          </div>
          <div class="fav-info">
            <h4 @click="$router.push(`/item/${item.id}`)">{{ item.title }}</h4>
            <div class="fav-meta">
              <span class="fav-price">¥{{ item.price }}</span>
              <el-tag size="small" :type="item.status === 'approved' ? 'success' : 'info'">
                {{ item.status === 'approved' ? '在售' : item.status === 'sold' ? '已售' : '下架' }}
              </el-tag>
            </div>
            <div class="fav-actions">
              <span class="fav-time">收藏于 {{ item.fav_time }}</span>
              <el-button link type="danger" size="small" @click="handleRemove(item.id)">取消收藏</el-button>
            </div>
          </div>
        </div>
        <el-empty v-if="!loading && items.length === 0" description="暂无收藏" />
      </div>
      <div class="pagination-wrap" v-if="total > 0">
        <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total"
          :page-sizes="[12,24]" layout="total, sizes, prev, pager, next" @current-change="loadFavorites" @size-change="loadFavorites" />
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getMyFavorites, removeFavorite } from '../../api'

const items = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(12)
const total = ref(0)

const getImageUrl = (img) => img && !img.startsWith('http') && !img.startsWith('/api') ? `/api/uploads/${img}` : img

const loadFavorites = async () => {
  loading.value = true
  try {
    const res = await getMyFavorites({ page: page.value, size: pageSize.value })
    items.value = res.data.list
    total.value = res.data.total
  } catch (e) {}
  loading.value = false
}

const handleRemove = async (itemId) => {
  try {
    await removeFavorite(itemId)
    ElMessage.success('已取消收藏')
    loadFavorites()
  } catch (e) {}
}

onMounted(() => loadFavorites())
</script>

<style scoped>
.fav-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
}
.fav-card {
  display: flex;
  gap: 12px;
  padding: 12px;
  background: #fafafa;
  border-radius: 8px;
  transition: all 0.2s;
}
.fav-card:hover { background: #f0f2f5; }
.fav-img {
  width: 80px;
  height: 80px;
  border-radius: 6px;
  overflow: hidden;
  flex-shrink: 0;
  cursor: pointer;
}
.fav-img img { width: 100%; height: 100%; object-fit: cover; }
.no-img { width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; background: #f0f0f0; color: #c0c4cc; }
.fav-info { flex: 1; display: flex; flex-direction: column; }
.fav-info h4 { font-size: 14px; cursor: pointer; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.fav-info h4:hover { color: #2F54EB; }
.fav-meta { display: flex; align-items: center; gap: 8px; margin-top: 6px; }
.fav-price { font-size: 16px; font-weight: 600; color: #f5222d; }
.fav-actions { display: flex; align-items: center; justify-content: space-between; margin-top: auto; }
.fav-time { font-size: 12px; color: #c0c4cc; }
</style>
