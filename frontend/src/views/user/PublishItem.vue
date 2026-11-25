<template>
  <div class="publish-page">
    <el-page-header @back="$router.back()" :content="isEdit ? '编辑物品' : '发布闲置物品'" style="margin-bottom:20px;" />
    <el-card class="page-card" shadow="never">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="100px" size="large" style="max-width:700px;">
        <el-form-item label="物品名称" prop="title">
          <el-input v-model="form.title" placeholder="请输入物品名称" maxlength="50" show-word-limit />
        </el-form-item>
        <el-form-item label="物品分类" prop="category_id">
          <el-select v-model="form.category_id" placeholder="请选择分类" style="width:100%;">
            <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="物品图片" prop="images">
          <ImageUpload v-model="form.images" :limit="5" />
          <div class="upload-tip">最多上传5张图片，支持jpg/png/gif格式</div>
        </el-form-item>
        <el-form-item label="新旧程度" prop="item_condition">
          <el-radio-group v-model="form.item_condition">
            <el-radio value="全新">全新</el-radio>
            <el-radio value="几乎全新">几乎全新</el-radio>
            <el-radio value="轻微使用">轻微使用</el-radio>
            <el-radio value="明显使用">明显使用</el-radio>
            <el-radio value="需要维修">需要维修</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="出售价格" prop="price">
              <el-input-number v-model="form.price" :min="0" :precision="2" :step="1" style="width:100%;" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="原价">
              <el-input-number v-model="form.original_price" :min="0" :precision="2" :step="1" style="width:100%;" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="交易方式" prop="trade_method">
          <el-radio-group v-model="form.trade_method">
            <el-radio value="面交">面交</el-radio>
            <el-radio value="邮寄">邮寄</el-radio>
            <el-radio value="都可以">都可以</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="交易地点">
          <el-input v-model="form.location" placeholder="如：东区图书馆门口" />
        </el-form-item>
        <el-form-item label="物品描述" prop="description">
          <el-input v-model="form.description" type="textarea" :rows="4" placeholder="请描述物品的详细信息..." maxlength="500" show-word-limit />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" :loading="submitting" @click="handleSubmit">
            {{ isEdit ? '保存修改' : '发布物品' }}
          </el-button>
          <el-button @click="$router.back()">取消</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { publishItem, updateItem, getItemDetail, getCategoryList } from '../../api'
import ImageUpload from '../../components/ImageUpload.vue'

const route = useRoute()
const router = useRouter()
const formRef = ref(null)
const submitting = ref(false)
const categories = ref([])
const isEdit = computed(() => !!route.params.id)

const form = ref({
  title: '', category_id: '', description: '',
  item_condition: '轻微使用', price: 0, original_price: 0,
  trade_method: '面交', location: '', images: []
})

const rules = {
  title: [{ required: true, message: '请输入物品名称', trigger: 'blur' }],
  category_id: [{ required: true, message: '请选择分类', trigger: 'change' }],
  price: [{ required: true, message: '请输入价格', trigger: 'blur' }],
  description: [{ required: true, message: '请输入物品描述', trigger: 'blur' }]
}

const loadCategories = async () => {
  try {
    const res = await getCategoryList()
    categories.value = res.data
  } catch (e) {}
}

const loadItem = async () => {
  if (!isEdit.value) return
  try {
    const res = await getItemDetail(route.params.id)
    const d = res.data
    form.value = {
      title: d.title, category_id: d.category_id, description: d.description,
      item_condition: d.item_condition, price: d.price, original_price: d.original_price,
      trade_method: d.trade_method, location: d.location, images: d.images || []
    }
  } catch (e) {}
}

const handleSubmit = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  submitting.value = true
  try {
    if (isEdit.value) {
      await updateItem(route.params.id, form.value)
      ElMessage.success('物品更新成功')
    } else {
      await publishItem(form.value)
      ElMessage.success('物品发布成功，等待审核')
    }
    router.push('/my-items')
  } catch (e) {}
  submitting.value = false
}

onMounted(() => {
  loadCategories()
  loadItem()
})
</script>

<style scoped>
.upload-tip {
  font-size: 12px;
  color: #909399;
  margin-top: 4px;
}
</style>
