<template>
  <div>
    <el-row :gutter="20">
      <el-col :span="14">
        <el-card shadow="never" class="page-card">
          <template #header><span style="font-weight:600;">个人信息</span></template>
          <el-form :model="form" ref="formRef" :rules="rules" label-width="90px" style="max-width:480px;">
            <el-form-item label="头像">
              <div style="display:flex;align-items:center;gap:16px;">
                <el-avatar :size="64" :src="avatarUrl || undefined">{{ form.nickname?.charAt(0) }}</el-avatar>
                <ImageUpload v-model="form.avatar" :limit="1" />
              </div>
            </el-form-item>
            <el-form-item label="用户名"><el-input :model-value="form.username" disabled /></el-form-item>
            <el-form-item label="昵称" prop="nickname"><el-input v-model="form.nickname" /></el-form-item>
            <el-form-item label="邮箱" prop="email"><el-input v-model="form.email" /></el-form-item>
            <el-form-item label="手机号" prop="phone"><el-input v-model="form.phone" /></el-form-item>
            <el-form-item><el-button type="primary" :loading="saving" @click="handleSave">保存修改</el-button></el-form-item>
          </el-form>
        </el-card>
      </el-col>
      <el-col :span="10">
        <el-card shadow="never" class="page-card">
          <template #header><span style="font-weight:600;">修改密码</span></template>
          <el-form :model="pwdForm" ref="pwdRef" :rules="pwdRules" label-width="90px">
            <el-form-item label="原密码" prop="old_password"><el-input v-model="pwdForm.old_password" type="password" show-password /></el-form-item>
            <el-form-item label="新密码" prop="new_password"><el-input v-model="pwdForm.new_password" type="password" show-password /></el-form-item>
            <el-form-item label="确认密码" prop="confirm"><el-input v-model="pwdForm.confirm" type="password" show-password /></el-form-item>
            <el-form-item><el-button type="primary" :loading="pwdSaving" @click="handlePwd">修改密码</el-button></el-form-item>
          </el-form>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getProfile, updateProfile, changePassword } from '../../api'
import ImageUpload from '../../components/ImageUpload.vue'
import { useUserStore } from '../../store'

const store = useUserStore()
const formRef = ref(null)
const saving = ref(false)
const form = ref({ username: '', nickname: '', email: '', phone: '', avatar: '' })
const rules = { nickname: [{ required: true, message: '请输入昵称', trigger: 'blur' }] }

const avatarUrl = computed(() => {
  if (!form.value.avatar) return ''
  return form.value.avatar.startsWith('http') || form.value.avatar.startsWith('/api') ? form.value.avatar : `/api/uploads/${form.value.avatar}`
})

const loadProfile = async () => {
  try {
    const res = await getProfile()
    const u = res.data
    form.value = { username: u.username, nickname: u.nickname, email: u.email || '', phone: u.phone || '', avatar: u.avatar || '' }
  } catch (e) {}
}

const handleSave = async () => {
  await formRef.value.validate()
  saving.value = true
  try {
    await updateProfile({ nickname: form.value.nickname, email: form.value.email, phone: form.value.phone, avatar: form.value.avatar })
    ElMessage.success('保存成功')
    store.userInfo = { ...store.userInfo, nickname: form.value.nickname, avatar: form.value.avatar }
  } catch (e) {}
  saving.value = false
}

const pwdRef = ref(null)
const pwdSaving = ref(false)
const pwdForm = ref({ old_password: '', new_password: '', confirm: '' })
const pwdRules = {
  old_password: [{ required: true, message: '请输入原密码', trigger: 'blur' }],
  new_password: [{ required: true, message: '请输入新密码', trigger: 'blur' }, { min: 6, message: '密码至少6位', trigger: 'blur' }],
  confirm: [{
    validator: (_, v, cb) => v !== pwdForm.value.new_password ? cb(new Error('两次密码不一致')) : cb(),
    trigger: 'blur'
  }]
}
const handlePwd = async () => {
  await pwdRef.value.validate()
  pwdSaving.value = true
  try {
    await changePassword({ old_password: pwdForm.value.old_password, new_password: pwdForm.value.new_password })
    ElMessage.success('密码修改成功')
    pwdForm.value = { old_password: '', new_password: '', confirm: '' }
  } catch (e) {}
  pwdSaving.value = false
}

onMounted(() => loadProfile())
</script>
