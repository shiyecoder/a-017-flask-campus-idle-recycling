<template>
  <div class="login-page">
    <div class="login-bg">
      <div class="bg-shape shape-1"></div>
      <div class="bg-shape shape-2"></div>
      <div class="bg-shape shape-3"></div>
    </div>
    <div class="login-container">
      <div class="login-left">
        <div class="brand-area">
          <div class="brand-icon">
            <el-icon :size="48" color="#fff"><Refresh /></el-icon>
          </div>
          <h1>校园闲置资源回收系统</h1>
          <p class="brand-desc">让闲置流转起来，共建绿色校园</p>
          <div class="feature-list">
            <div class="feature-item">
              <el-icon :size="18"><CircleCheck /></el-icon>
              <span>随手发布闲置物品</span>
            </div>
            <div class="feature-item">
              <el-icon :size="18"><CircleCheck /></el-icon>
              <span>快速匹配交易需求</span>
            </div>
            <div class="feature-item">
              <el-icon :size="18"><CircleCheck /></el-icon>
              <span>安全便捷校内交易</span>
            </div>
          </div>
        </div>
      </div>
      <div class="login-right">
        <div class="login-form-area">
          <h2>欢迎登录</h2>
          <p class="form-subtitle">请输入您的账户信息</p>
          <el-form ref="formRef" :model="form" :rules="rules" size="large" @keyup.enter="handleLogin">
            <el-form-item prop="username">
              <el-input v-model="form.username" placeholder="请输入用户名" :prefix-icon="User" />
            </el-form-item>
            <el-form-item prop="password">
              <el-input v-model="form.password" type="password" placeholder="请输入密码" show-password :prefix-icon="Lock" />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" :loading="loading" @click="handleLogin" class="login-btn">
                登 录
              </el-button>
            </el-form-item>
          </el-form>
          <div class="form-footer">
            <span>还没有账号？</span>
            <router-link to="/register" class="link">立即注册</router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, shallowRef } from 'vue'
import { useRouter } from 'vue-router'
import { User, Lock } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import { login } from '../api'
import { useUserStore } from '../store'

const router = useRouter()
const userStore = useUserStore()
const formRef = ref(null)
const loading = ref(false)

const form = ref({ username: '', password: '' })
const rules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }]
}

const handleLogin = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  loading.value = true
  try {
    const res = await login(form.value)
    userStore.setLogin(res.data.token, res.data.user)
    ElMessage.success('登录成功')
    if (res.data.user.role === 'admin') {
      router.push('/admin')
    } else {
      router.push('/home')
    }
  } catch (e) {}
  loading.value = false
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #667eea 0%, #2F54EB 50%, #1d3a8a 100%);
  position: relative;
  overflow: hidden;
}
.login-bg {
  position: absolute;
  inset: 0;
  overflow: hidden;
}
.bg-shape {
  position: absolute;
  border-radius: 50%;
  opacity: 0.08;
  background: #fff;
}
.shape-1 { width: 600px; height: 600px; top: -200px; right: -100px; }
.shape-2 { width: 400px; height: 400px; bottom: -150px; left: -100px; }
.shape-3 { width: 200px; height: 200px; top: 40%; left: 30%; }
.login-container {
  display: flex;
  width: 880px;
  min-height: 500px;
  background: #fff;
  border-radius: 16px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.15);
  overflow: hidden;
  z-index: 1;
}
.login-left {
  width: 400px;
  background: linear-gradient(135deg, #2F54EB 0%, #1d3a8a 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 40px;
}
.brand-area {
  color: #fff;
  text-align: center;
}
.brand-icon {
  width: 80px;
  height: 80px;
  border-radius: 20px;
  background: rgba(255,255,255,0.15);
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 24px;
}
.brand-area h1 {
  font-size: 22px;
  margin-bottom: 12px;
  font-weight: 600;
}
.brand-desc {
  font-size: 14px;
  opacity: 0.8;
  margin-bottom: 36px;
}
.feature-list {
  text-align: left;
  display: flex;
  flex-direction: column;
  gap: 16px;
}
.feature-item {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 14px;
  opacity: 0.9;
}
.login-right {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 40px 50px;
}
.login-form-area {
  width: 100%;
  max-width: 340px;
}
.login-form-area h2 {
  font-size: 26px;
  color: #1a1a1a;
  margin-bottom: 8px;
  font-weight: 600;
}
.form-subtitle {
  font-size: 14px;
  color: #909399;
  margin-bottom: 32px;
}
.login-btn {
  width: 100%;
  height: 44px;
  font-size: 16px;
  border-radius: 8px;
}
.form-footer {
  text-align: center;
  font-size: 14px;
  color: #909399;
  margin-top: 20px;
}
.link {
  color: #2F54EB;
  font-weight: 500;
  margin-left: 4px;
}
.link:hover {
  text-decoration: underline;
}
</style>
