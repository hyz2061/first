import './assets/main.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import 'axios'

import App from './App.vue'
import router from './router'
// import LoginView from './components/LoginView.vue'

import './style.css'

// Tailwind配置
const tailwindConfig = {
  theme: {
    extend: {
      colors: {
        primary: '#3B82F6',
        secondary: '#10B981',
        accent: '#8B5CF6',
        dark: '#1F2937',
        light: '#F9FAFB',
      },
      fontFamily: {
        inter: ['Inter', 'sans-serif'],
      },
    },
  },
}

const app = createApp(App)

app.use(createPinia())
app.use(router)
app.use(ElementPlus)

app.mount('#app')
