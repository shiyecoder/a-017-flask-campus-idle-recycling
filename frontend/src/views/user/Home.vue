<template>
  <div class="home-page">
    <!-- 搜索区域 -->
    <div class="search-section">
      <h2>发现校园好物</h2>
      <p>搜索你需要的闲置物品，开始绿色循环</p>
      <div class="search-bar">
        <el-input v-model="keyword" placeholder="搜索物品名称..." size="large" @keyup.enter="doSearch" clearable>
          <template #append>
            <el-button :icon="Search" @click="doSearch">搜索</el-button>
          </template>
        </el-input>
      </div>
    </div>

    <!-- 公告横幅 -->
    <div class="announce-bar" v-if="latestAnnouncement">
      <el-icon><Bell /></el-icon>
      <span class="announce-text">{{ latestAnnouncement.title }}</span>
      <router-link to="/announcements" class="announce-link">查看全部 →</router-link>
    </div>

    <!-- 分类导航 -->
    <div class="category-section">
      <div class="section-header">
        <h3>物品分类</h3>
      </div>
      <div class="category-list">
        <div class="category-card" :class="{ active: selectedCategory === '' }" @click="selectCategory('')">
          <el-icon :size="28"><Grid /></el-icon>
          <span>全部</span>
        </div>
        <div class="category-card" :class="{ active: selectedCategory == c.id }" v-for="c in categories" :key="c.id" @click="selectCategory(c.id)">
          <el-icon :size="28"><component :is="c.icon || 'Folder'" /></el-icon>
          <span>{{ c.name }}</span>
          <small>{{ c.item_count }}件</small>
        </div>
      </div>
    </div>

    <!-- 排序 -->
    <div class="filter-bar">
      <div class="section-header">
        <h3>{{ selectedCategoryName || '全部物品' }}</h3>
        <span class="total-text">共 {{ total }} 件</span>
      </div>
      <div class="sort-btns">
        <el-radio-group v-model="sortType" size="small" @change="loadItems">
          <el-radio-button value="newest">最新发布</el-radio-button>
          <el-radio-button value="price_asc">价格 ↑</el-radio-button>
          <el-radio-button value="price_desc">价格 ↓</el-radio-button>
          <el-radio-button value="views">最多浏览</el-radio-button>
        </el-radio-group>
      </div>
    </div>

    <!-- 物品列表 -->
    <div class="item-grid" v-loading="loading">
      <div class="item-card" v-for="item in items" :key="item.id" @click="$router.push(`/item/${item.id}`)">
        <div class="item-img">
          <img v-if="item.images && item.images.length > 0" :src="getImageUrl(item.images[0])" :alt="item.title" />
          <div v-else class="no-img">
            <el-icon :size="36"><Picture /></el-icon>
          </div>
          <span class="item-condition">{{ item.item_condition }}</span>
        </div>
        <div class="item-info">
          <h4 class="item-title">{{ item.title }}</h4>
          <div class="item-meta">
            <span class="item-price">¥{{ item.price }}</span>
            <span class="item-original" v-if="item.original_price">¥{{ item.original_price }}</span>
          </div>
          <div class="item-footer">
            <span class="item-publisher">{{ item.publisher_name }}</span>
            <span class="item-views"><el-icon><View /></el-icon> {{ item.view_count }}</span>
          </div>
        </div>
      </div>
      <el-empty v-if="!loading && items.length === 0" description="暂无物品" />
    </div>

    <!-- 分页 -->
    <div class="pagination-wrap" v-if="total > 0">
      <el-pagination
        v-model:current-page="page"
        v-model:page-size="pageSize"
        :total="total"
        :page-sizes="[12, 24, 36]"
        layout="total, sizes, prev, pager, next"
        @current-change="loadItems"
        @size-change="loadItems"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { Search } from '@element-plus/icons-vue'
import { getItemList, getCategoryList, getPublicAnnouncements } from '../../api'

const keyword = ref('')
const selectedCategory = ref('')
const sortType = ref('newest')
const page = ref(1)
const pageSize = ref(12)
const total = ref(0)
const items = ref([])
const categories = ref([])
const loading = ref(false)
const latestAnnouncement = ref(null)

const selectedCategoryName = computed(() => {
  if (!selectedCategory.value) return ''
  const c = categories.value.find(c => c.id == selectedCategory.value)
  return c ? c.name : ''
})

const getImageUrl = (img) => {
  if (!img) return ''
  if (img.startsWith('http') || img.startsWith('/api')) return img
  return `/api/uploads/${img}`
}

const loadItems = async () => {
  loading.value = true
  try {
    const res = await getItemList({
      page: page.value,
      size: pageSize.value,
      category_id: selectedCategory.value,
      keyword: keyword.value,
      sort: sortType.value
    })
    items.value = res.data.list
    total.value = res.data.total
  } catch (e) {}
  loading.value = false
}

const loadCategories = async () => {
  try {
    const res = await getCategoryList()
    categories.value = res.data
  } catch (e) {}
}

const loadAnnouncement = async () => {
  try {
    const res = await getPublicAnnouncements({ page: 1, size: 1 })
    if (res.data.list.length > 0) {
      latestAnnouncement.value = res.data.list[0]
    }
  } catch (e) {}
}

const selectCategory = (id) => {
  selectedCategory.value = id
  page.value = 1
  loadItems()
}

const doSearch = () => {
  page.value = 1
  loadItems()
}

onMounted(() => {
  loadCategories()
  loadItems()
  loadAnnouncement()
})
</script>

<style scoped>
.search-section {
  text-align: center;
  padding: 40px 20px 30px;
  background: linear-gradient(135deg, #2F54EB 0%, #1d3a8a 100%);
  border-radius: 12px;
  color: #fff;
  margin-bottom: 20px;
}
.search-section h2 {
  font-size: 28px;
  margin-bottom: 8px;
}
.search-section p {
  opacity: 0.8;
  margin-bottom: 24px;
  font-size: 15px;
}
.search-bar {
  max-width: 560px;
  margin: 0 auto;
}
.announce-bar {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 20px;
  background: #e8f4fd;
  border-radius: 8px;
  margin-bottom: 20px;
  font-size: 14px;
  color: #1890ff;
}
.announce-text {
  flex: 1;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.announce-link {
  color: #2F54EB;
  font-weight: 500;
  white-space: nowrap;
}
.section-header {
  display: flex;
  align-items: center;
  gap: 12px;
}
.section-header h3 {
  font-size: 18px;
  color: #1a1a1a;
}
.total-text {
  font-size: 13px;
  color: #909399;
}
.category-section {
  margin-bottom: 24px;
}
.category-list {
  display: flex;
  gap: 12px;
  margin-top: 16px;
  overflow-x: auto;
  padding-bottom: 8px;
}
.category-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  padding: 16px 20px;
  background: #fff;
  border-radius: 10px;
  cursor: pointer;
  min-width: 90px;
  transition: all 0.2s;
  border: 2px solid transparent;
  font-size: 13px;
  color: #606266;
}
.category-card:hover {
  border-color: #2F54EB;
  color: #2F54EB;
}
.category-card.active {
  border-color: #2F54EB;
  background: rgba(47,84,235,0.06);
  color: #2F54EB;
}
.category-card small {
  font-size: 11px;
  color: #909399;
}
.filter-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;
}
.item-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  min-height: 200px;
}
.item-card {
  background: #fff;
  border-radius: 10px;
  overflow: hidden;
  cursor: pointer;
  transition: all 0.2s;
  border: 1px solid #f0f0f0;
}
.item-card:hover {
  box-shadow: 0 4px 16px rgba(0,0,0,0.1);
  transform: translateY(-2px);
}
.item-img {
  position: relative;
  height: 180px;
  background: #f5f5f5;
  overflow: hidden;
}
.item-img img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.no-img {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #c0c4cc;
}
.item-condition {
  position: absolute;
  top: 8px;
  left: 8px;
  background: rgba(0,0,0,0.55);
  color: #fff;
  font-size: 11px;
  padding: 2px 8px;
  border-radius: 4px;
}
.item-info {
  padding: 12px;
}
.item-title {
  font-size: 14px;
  color: #303133;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
  margin-bottom: 8px;
  font-weight: 500;
}
.item-meta {
  display: flex;
  align-items: baseline;
  gap: 8px;
  margin-bottom: 8px;
}
.item-price {
  font-size: 18px;
  font-weight: 700;
  color: #f5222d;
}
.item-original {
  font-size: 12px;
  color: #c0c4cc;
  text-decoration: line-through;
}
.item-footer {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 12px;
  color: #909399;
}
.item-views {
  display: flex;
  align-items: center;
  gap: 3px;
}
</style>
