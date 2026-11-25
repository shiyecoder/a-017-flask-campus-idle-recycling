<template>
  <div class="image-upload">
    <el-upload
      :action="uploadUrl"
      :headers="headers"
      list-type="picture-card"
      :file-list="fileList"
      :on-success="handleSuccess"
      :on-remove="handleRemove"
      :before-upload="beforeUpload"
      :limit="limit"
      accept="image/*"
    >
      <el-icon><Plus /></el-icon>
    </el-upload>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import { ElMessage } from 'element-plus'
import { uploadUrl } from '../api'

const props = defineProps({
  modelValue: { type: Array, default: () => [] },
  limit: { type: Number, default: 5 }
})
const emit = defineEmits(['update:modelValue'])

const headers = computed(() => ({
  Authorization: `Bearer ${localStorage.getItem('token') || ''}`
}))

const fileList = ref([])

watch(() => props.modelValue, (val) => {
  if (val && val.length > 0 && fileList.value.length === 0) {
    fileList.value = val.map((url, idx) => ({
      name: `image_${idx}`,
      url: url.startsWith('http') || url.startsWith('/api') ? url : `/api/uploads/${url}`
    }))
  }
}, { immediate: true })

const beforeUpload = (file) => {
  const isImage = file.type.startsWith('image/')
  const isLt5M = file.size / 1024 / 1024 < 5
  if (!isImage) {
    ElMessage.error('只能上传图片文件')
    return false
  }
  if (!isLt5M) {
    ElMessage.error('图片大小不能超过5MB')
    return false
  }
  return true
}

const handleSuccess = (response) => {
  if (response.code === 200) {
    const images = [...props.modelValue, response.data.filename]
    emit('update:modelValue', images)
  } else {
    ElMessage.error(response.msg || '上传失败')
  }
}

const handleRemove = (file) => {
  let filename = ''
  if (file.response) {
    filename = file.response.data.filename
  } else if (file.url) {
    filename = file.url.split('/').pop()
  }
  const images = props.modelValue.filter(img => img !== filename)
  emit('update:modelValue', images)
  fileList.value = fileList.value.filter(f => f.uid !== file.uid)
}
</script>

<style scoped>
.image-upload :deep(.el-upload--picture-card) {
  width: 100px;
  height: 100px;
}
.image-upload :deep(.el-upload-list__item) {
  width: 100px;
  height: 100px;
}
</style>
