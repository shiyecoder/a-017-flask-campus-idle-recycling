<template>
  <div class="profile-page">
    <h2 style="margin-bottom:16px;">个人中心</h2>
    <el-row :gutter="20">
      <el-col :span="16">
        <el-card class="page-card" shadow="never" header="个人信息">
          <el-form ref="formRef" :model="form" label-width="90px" size="large" style="max-width:500px;">
            <el-form-item label="头像">
              <ImageUpload v-model="avatarList" :limit="1" />
            </el-form-item>
            <el-form-item label="用户名">
              <el-input :value="form.username" disabled />
            </el-form-item>
            <el-form-item label="姓名">
              <el-input v-model="form.real_name" placeholder="请输入姓名" />
            </el-form-item>
            <el-form-item label="学号">
              <el-input v-model="form.student_id" placeholder="请输入学号" />
            </el-form-item>
            <el-form-item label="手机号">
              <el-input v-model="form.phone" placeholder="请输入手机号" />
            </el-form-item>
            <el-form-item label="邮箱">
              <el-input v-model="form.email" placeholder="请输入邮箱" />
            </el-form-item>
            <el-form-item label="宿舍地址">
              <el-input v-model="form.dormitory" placeholder="请输入宿舍地址" />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" :loading="saving" @click="handleSave">保存修改</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card class="page-card" shadow="never" header="修改密码">
          <el-form ref="pwdFormRef" :model="pwdForm" :rules="pwdRules" label-width="90px" size="default">
            <el-form-item label="旧密码" prop="old_password">
              <el-input v-model="pwdForm.old_password" type="password" show-password />
            </el-form-item>
            <el-form-item label="新密码" prop="new_password">
              <el-input v-model="pwdForm.new_password" type="password" show-password />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="handleChangePwd">修改密码</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { ElMessage } from 'element-plus'
import { getProfile, updateProfile, changePassword } from '../../api'
import { useUserStore } from '../../store'
import ImageUpload from '../../components/ImageUpload.vue'

const userStore = useUserStore()
const formRef = ref(null)
const pwdFormRef = ref(null)
const saving = ref(false)

const form = ref({ username: '', real_name: '', phone: '', email: '', student_id: '', dormitory: '', avatar: '' })
const avatarList = ref([])
const pwdForm = ref({ old_password: '', new_password: '' })
const pwdRules = {
  old_password: [{ required: true, message: '请输入旧密码', trigger: 'blur' }],
  new_password: [{ required: true, message: '请输入新密码', trigger: 'blur' }, { min: 6, message: '至少6位', trigger: 'blur' }]
}

watch(avatarList, (val) => {
  form.value.avatar = val.length > 0 ? val[0] : ''
})

const loadProfile = async () => {
  try {
    const res = await getProfile()
    form.value = res.data
    if (res.data.avatar) avatarList.value = [res.data.avatar]
  } catch (e) {}
}

const handleSave = async () => {
  saving.value = true
  try {
    await updateProfile(form.value)
    ElMessage.success('保存成功')
    userStore.updateUser(form.value)
  } catch (e) {}
  saving.value = false
}

const handleChangePwd = async () => {
  const valid = await pwdFormRef.value.validate().catch(() => false)
  if (!valid) return
  try {
    await changePassword(pwdForm.value)
    ElMessage.success('密码修改成功')
    pwdForm.value = { old_password: '', new_password: '' }
  } catch (e) {}
}

onMounted(() => loadProfile())
</script>
