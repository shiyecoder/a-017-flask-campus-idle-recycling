<template>
  <div class="user-layout">
    <header class="header">
      <div class="header-inner">
        <div class="logo" @click="$router.push('/home')">
          <el-icon :size="24"><Refresh /></el-icon>
          <span>校园闲置资源回收</span>
        </div>
        <nav class="nav-menu">
          <router-link to="/home" :class="{'active': $route.path === '/home'}">首页</router-link>
          <router-link to="/announcements" :class="{'active': $route.path === '/announcements'}">公告</router-link>
          <template v-if="userStore.isLoggedIn">
            <router-link to="/publish" :class="{'active': $route.path === '/publish'}">发布物品</router-link>
            <router-link to="/my-items" :class="{'active': $route.path === '/my-items'}">我的物品</router-link>
            <router-link to="/my-favorites" :class="{'active': $route.path === '/my-favorites'}">我的收藏</router-link>
            <router-link to="/my-trades" :class="{'active': $route.path === '/my-trades'}">我的交易</router-link>
            <router-link to="/messages" :class="{'active': $route.path === '/messages'}">
              消息
              <el-badge v-if="unreadCount > 0" :value="unreadCount" :max="99" class="msg-badge" />
            </router-link>
          </template>
        </nav>
        <div class="header-right">
          <template v-if="userStore.isLoggedIn">
            <el-dropdown @command="handleCommand">
              <span class="user-info">
                <el-avatar :size="32" :src="userStore.user.avatar ? '/api/uploads/' + userStore.user.avatar : ''" icon="User" />
                <span class="username">{{ userStore.user.real_name || userStore.user.username }}</span>
                <el-icon><ArrowDown /></el-icon>
              </span>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item command="profile">个人中心</el-dropdown-item>
                  <el-dropdown-item v-if="userStore.isAdmin" command="admin">管理后台</el-dropdown-item>
                  <el-dropdown-item command="logout" divided>退出登录</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </template>
          <template v-else>
            <el-button type="primary" @click="$router.push('/login')">登录</el-button>
            <el-button @click="$router.push('/register')">注册</el-button>
          </template>
        </div>
      </div>
    </header>
    <main class="main-content">
      <router-view />
    </main>
    <footer class="footer">
      <p>© 2025 校园闲置资源回收系统 All Rights Reserved</p>
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../store'
import { getUnreadCount } from '../api'

const router = useRouter()
const userStore = useUserStore()
const unreadCount = ref(0)

const loadUnreadCount = async () => {
  if (userStore.isLoggedIn) {
    try {
      const res = await getUnreadCount()
      unreadCount.value = res.data
    } catch (e) {}
  }
}

onMounted(() => {
  loadUnreadCount()
  setInterval(loadUnreadCount, 30000)
})

const handleCommand = (cmd) => {
  if (cmd === 'profile') router.push('/profile')
  else if (cmd === 'admin') router.push('/admin')
  else if (cmd === 'logout') {
    userStore.logout()
    router.push('/login')
  }
}
</script>

<style scoped>
.user-layout {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}
.header {
  background: #fff;
  box-shadow: 0 1px 4px rgba(0,0,0,0.08);
  position: sticky;
  top: 0;
  z-index: 100;
}
.header-inner {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  height: 60px;
  padding: 0 20px;
}
.logo {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 18px;
  font-weight: 600;
  color: #2F54EB;
  cursor: pointer;
  white-space: nowrap;
}
.nav-menu {
  display: flex;
  align-items: center;
  gap: 4px;
  margin-left: 40px;
  flex: 1;
}
.nav-menu a {
  padding: 8px 16px;
  border-radius: 6px;
  font-size: 14px;
  color: #606266;
  transition: all 0.2s;
  position: relative;
}
.nav-menu a:hover, .nav-menu a.active {
  color: #2F54EB;
  background: rgba(47,84,235,0.06);
}
.msg-badge {
  position: absolute;
  top: 2px;
  right: 2px;
}
.header-right {
  display: flex;
  align-items: center;
  gap: 12px;
}
.user-info {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  font-size: 14px;
  color: #303133;
}
.username {
  max-width: 100px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.main-content {
  flex: 1;
  max-width: 1200px;
  width: 100%;
  margin: 20px auto;
  padding: 0 20px;
}
.footer {
  text-align: center;
  padding: 20px;
  color: #909399;
  font-size: 13px;
  background: #fff;
  border-top: 1px solid #f0f0f0;
}
</style>
