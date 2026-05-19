<template>
  <div class="container">
    <el-card shadow="hover" class="box">
      <h2 style="text-align:center; margin-bottom:20px">遥感图像目标检测平台</h2>

      <el-upload
        class="upload"
        drag
        :auto-upload="false"
        :on-change="getFile"
        accept="image/*"
      >
        <el-icon size="60"><UploadFilled /></el-icon>
        <div class="el-upload__text">拖拽或点击上传图片</div>
      </el-upload>

      <el-button
        type="primary"
        size="large"
        style="width:100%; margin-top:20px"
        :loading="loading"
        @click="uploadImage"
      >
        开始检测
      </el-button>
    </el-card>

    <el-card shadow="hover" class="box" style="margin-top:20px" v-if="resultUrl">
      <h3 style="text-align:center; margin-bottom:10px">检测结果</h3>
      <img :src="resultUrl" style="width:100%; border-radius:8px" />
    </el-card>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { UploadFilled } from '@element-plus/icons-vue'
import axios from 'axios'
import { ElMessage } from 'element-plus'

const file = ref(null)
const loading = ref(false)
const resultUrl = ref('')

const getFile = (f) => {
  file.value = f.raw
  resultUrl.value = ''
}

const uploadImage = async () => {
  if (!file.value) {
    ElMessage.warning('请先选择图片')
    return
  }

  loading.value = true
  const formData = new FormData()
  formData.append('file', file.value)

  try {
    const res = await axios.post('/api/detect/', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
      responseType: 'blob'
    })

    const url = URL.createObjectURL(res.data)
    resultUrl.value = url
    ElMessage.success('检测完成')
  } catch (err) {
    ElMessage.error('检测失败')
    console.error(err)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.container {
  max-width: 900px;
  margin: 30px auto;
  padding: 0 20px;
}

.box {
  padding: 25px;
}
</style>