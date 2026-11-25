import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// 端口与后端地址支持环境变量覆盖，避免多份代码同时启动时撞端口
const API_TARGET = process.env.VITE_API_TARGET || 'http://127.0.0.1:5000'
const PORT = Number(process.env.VITE_PORT) || 3000

export default defineConfig({
  plugins: [vue()],
  server: {
    port: PORT,
    proxy: {
      '/api': {
        target: API_TARGET,
        changeOrigin: true
      }
    }
  }
})
