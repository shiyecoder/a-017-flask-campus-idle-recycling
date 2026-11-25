<template>
  <div class="register-page">
    <div class="register-bg">
      <div class="bg-shape shape-1"></div>
      <div class="bg-shape shape-2"></div>
    </div>
    <div class="register-container">
      <div class="register-left">
        <div class="brand-area">
          <div class="brand-icon">
            <el-icon :size="48" color="#fff"><Refresh /></el-icon>
          </div>
          <h1>校园闲置资源回收系统</h1>
          <p class="brand-desc">加入我们，开始绿色循环之旅</p>
          <div class="stat-list">
            <div class="stat-item">
              <div class="stat-num">1000+</div>
              <div class="stat-label">注册用户</div>
            </div>
            <div class="stat-item">
              <div class="stat-num">500+</div>
              <div class="stat-label">在售物品</div>
            </div>
            <div class="stat-item">
              <div class="stat-num">300+</div>
              <div class="stat-label">成功交易</div>
            </div>
          </div>
        </div>
      </div>
      <div class="register-right">
        <div class="register-form-area">
          <h2>创建账户</h2>
          <p class="form-subtitle">填写以下信息完成注册</p>
          <el-form ref="formRef" :model="form" :rules="rules" size="large" label-position="top">
            <el-form-item prop="username" label="用户名">
              <el-input v-model="form.username" placeholder="设置用户名" />
            </el-form-item>
            <el-form-item prop="password" label="密码">
              <el-input v-model="form.password" type="password" placeholder="设置密码（至少6位）" show-password />
            </el-form-item>
            <el-form-item prop="confirmPassword" label="确认密码">
              <el-input v-model="form.confirmPassword" type="password" placeholder="再次输入密码" show-password />
            </el-form-item>
            <el-row :gutter="16">
              <el-col :span="12">
                <el-form-item prop="real_name" label="姓名">
                  <el-input v-model="form.real_name" placeholder="真实姓名" />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item prop="student_id" label="学号">
                  <el-input v-model="form.student_id" placeholder="学号" />
                </el-form-item>
              </el-col>
            </el-row>
            <el-form-item prop="phone" label="手机号">
              <el-input v-model="form.phone" placeholder="手机号码" />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" :loading="loading" @click="handleRegister" class="register-btn">
                注 册
              </el-button>
            </el-form-item>
          </el-form>
          <div class="form-footer">
            <span>已有账号？</span>
            <router-link to="/login" class="link">立即登录</router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { register } from '../api'

const router = useRouter()
const formRef = ref(null)
const loading = ref(false)

const form = ref({
  username: '', password: '', confirmPassword: '',
  real_name: '', student_id: '', phone: ''
})

const validatePass2 = (rule, value, callback) => {
  if (value !== form.value.password) {
    callback(new Error('两次输入的密码不一致'))
  } else {
    callback()
  }
}

const rules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码至少6个字符', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: '请确认密码', trigger: 'blur' },
    { validator: validatePass2, trigger: 'blur' }
  ],
  real_name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
  phone: [{ required: true, message: '请输入手机号', trigger: 'blur' }]
}

const handleRegister = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  loading.value = true
  try {
    await register(form.value)
    ElMessage.success('注册成功，请登录')
    router.push('/login')
  } catch (e) {}
  loading.value = false
}
</script>

<style scoped>
.register-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #667eea 0%, #2F54EB 50%, #1d3a8a 100%);
  position: relative;
  overflow: hidden;
  padding: 20px;
}
.register-bg {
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
.shape-1 { width: 500px; height: 500px; top: -150px; left: -100px; }
.shape-2 { width: 350px; height: 350px; bottom: -100px; right: -80px; }
.register-container {
  display: flex;
  width: 920px;
  background: #fff;
  border-radius: 16px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.15);
  overflow: hidden;
  z-index: 1;
}
.register-left {
  width: 360px;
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
  font-size: 20px;
  margin-bottom: 12px;
  font-weight: 600;
}
.brand-desc {
  font-size: 14px;
  opacity: 0.8;
  margin-bottom: 40px;
}
.stat-list {
  display: flex;
  gap: 24px;
}
.stat-item {
  text-align: center;
}
.stat-num {
  font-size: 24px;
  font-weight: 700;
}
.stat-label {
  font-size: 12px;
  opacity: 0.7;
  margin-top: 4px;
}
.register-right {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 36px 50px;
}
.register-form-area {
  width: 100%;
  max-width: 380px;
}
.register-form-area h2 {
  font-size: 26px;
  color: #1a1a1a;
  margin-bottom: 6px;
  font-weight: 600;
}
.form-subtitle {
  font-size: 14px;
  color: #909399;
  margin-bottom: 24px;
}
.register-btn {
  width: 100%;
  height: 44px;
  font-size: 16px;
  border-radius: 8px;
}
.form-footer {
  text-align: center;
  font-size: 14px;
  color: #909399;
  margin-top: 16px;
}
.link {
  color: #2F54EB;
  font-weight: 500;
  margin-left: 4px;
}
.link:hover {
  text-decoration: underline;
}
.register-form-area :deep(.el-form-item__label) {
  font-size: 13px;
  color: #606266;
  padding-bottom: 4px;
}
</style>
