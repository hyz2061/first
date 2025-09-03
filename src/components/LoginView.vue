<template>
  <div class="relative min-h-screen flex items-center justify-center p-4">
    <!-- 背景装饰 -->
    <div class="absolute inset-0 overflow-hidden -z-10">
      <div
        class="absolute top-0 left-0 w-full h-full bg-gradient-to-br from-blue-50 to-purple-50"
      ></div>
      <div class="absolute -top-40 -right-40 w-96 h-96 bg-primary/10 rounded-full blur-3xl"></div>
      <div
        class="absolute -bottom-20 -left-10 w-72 h-72 bg-secondary/10 rounded-full blur-3xl"
      ></div>
    </div>

    <!-- 主容器 -->
    <div
      class="w-full max-w-6xl mx-auto flex flex-col md:flex-row items-center justify-center gap-8 p-4"
    >
      <!-- 左侧装饰 -->
      <div class="hidden md:flex md:w-1/2 lg:w-3/5 flex-col items-center justify-center p-8">
        <div class="relative w-full max-w-lg">
          <div
            class="absolute -top-10 -left-10 w-20 h-20 bg-primary/20 rounded-xl blur-xl animate-float"
            style="animation-delay: 0s"
          ></div>
          <div
            class="absolute -bottom-5 -right-5 w-16 h-16 bg-secondary/20 rounded-xl blur-xl animate-float"
            style="animation-delay: 1s"
          ></div>
          <div
            class="absolute top-1/2 -right-8 -translate-y-1/2 w-12 h-12 bg-accent/20 rounded-xl blur-xl animate-float"
            style="animation-delay: 2s"
          ></div>

          <div class="relative bg-white rounded-2xl overflow-hidden shadow-2xl p-8 card-shadow">
            <div class="flex items-center gap-3 mb-6">
              <div class="w-10 h-10 rounded-lg bg-primary/10 flex items-center justify-center">
                <i class="fa-solid fa-shield-check text-primary text-xl"></i>
              </div>
              <h3 class="text-xl font-semibold text-dark">安全登录</h3>
            </div>
            <p class="text-gray-600 mb-6">
              您的账户安全是我们的首要任务，我们采用多重加密技术保护您的个人信息。
            </p>

            <div class="bg-gray-50 rounded-xl p-4 mb-6">
              <div class="flex items-start gap-3">
                <div
                  class="w-8 h-8 rounded-full bg-secondary/10 flex items-center justify-center mt-0.5"
                >
                  <i class="fa-solid fa-lock text-secondary"></i>
                </div>
                <div>
                  <h4 class="font-medium text-dark">数据加密</h4>
                  <p class="text-sm text-gray-500">所有传输数据均采用SSL加密，防止信息泄露。</p>
                </div>
              </div>
            </div>

            <div class="bg-gray-50 rounded-xl p-4 mb-6">
              <div class="flex items-start gap-3">
                <div
                  class="w-8 h-8 rounded-full bg-primary/10 flex items-center justify-center mt-0.5"
                >
                  <i class="fa-solid fa-shield-halved text-primary"></i>
                </div>
                <div>
                  <h4 class="font-medium text-dark">双重验证</h4>
                  <p class="text-sm text-gray-500">可选的双重验证方式，为您的账户提供额外保护。</p>
                </div>
              </div>
            </div>

            <div class="bg-gray-50 rounded-xl p-4">
              <div class="flex items-start gap-3">
                <div
                  class="w-8 h-8 rounded-full bg-accent/10 flex items-center justify-center mt-0.5"
                >
                  <i class="fa-solid fa-user-secret text-accent"></i>
                </div>
                <div>
                  <h4 class="font-medium text-dark">隐私保护</h4>
                  <p class="text-sm text-gray-500">
                    严格的隐私政策，不会向第三方分享您的个人信息。
                  </p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 右侧表单 -->
      <div
        class="w-full md:w-1/2 lg:w-2/5 bg-white rounded-3xl shadow-xl overflow-hidden card-shadow"
      >
        <div class="p-8">
          <!-- 切换按钮 -->
          <div class="flex mb-8 relative">
            <button
              @click="showLogin = true"
              :class="showLogin ? 'text-primary font-semibold' : 'text-gray-400'"
              class="flex-1 py-2 text-center transition-all duration-300 relative z-10"
            >
              登录
            </button>
            <button
              @click="showLogin = false"
              :class="!showLogin ? 'text-primary font-semibold' : 'text-gray-400'"
              class="flex-1 py-2 text-center transition-all duration-300 relative z-10"
            >
              注册
            </button>

            <!-- 指示器 -->
            <div
              class="absolute h-10 -bottom-1 bg-primary/10 rounded-full transition-all duration-300 ease-in-out"
              :style="{ width: showLogin ? '50%' : '50%', left: showLogin ? '0%' : '50%' }"
            ></div>
          </div>

          <!-- 登录表单 -->
          <div v-show="showLogin" class="form-transition">
            <h2 class="text-2xl font-bold text-dark mb-6">欢迎回来</h2>
            <p class="text-gray-500 mb-8">请登录您的账户继续访问</p>

            <form @submit.prevent="login">
              <div class="mb-6">
                <label for="login-email" class="block text-sm font-medium text-gray-700 mb-2"
                  >邮箱</label
                >
                <div class="relative">
                  <div
                    class="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none text-gray-400"
                  >
                    <i class="fa-solid fa-envelope"></i>
                  </div>
                  <input
                    type="email"
                    id="login-email"
                    v-model="loginForm.email"
                    class="w-full pl-10 pr-4 py-3 rounded-lg border border-gray-300 input-focus focus:ring-2 focus:ring-primary/30 focus:border-primary outline-none transition-all duration-300"
                    placeholder="请输入您的邮箱"
                  />
                </div>
              </div>

              <div class="mb-6">
                <div class="flex justify-between items-center mb-2">
                  <label for="login-password" class="block text-sm font-medium text-gray-700"
                    >密码</label
                  >
                  <a
                    href="#"
                    class="text-sm text-primary hover:text-primary/80 transition-colors duration-300"
                    >忘记密码?</a
                  >
                </div>
                <div class="relative">
                  <div
                    class="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none text-gray-400"
                  >
                    <i class="fa-solid fa-lock"></i>
                  </div>
                  <input
                    :type="loginForm.showPassword ? 'text' : 'password'"
                    id="login-password"
                    v-model="loginForm.password"
                    class="w-full pl-10 pr-10 py-3 rounded-lg border border-gray-300 input-focus focus:ring-2 focus:ring-primary/30 focus:border-primary outline-none transition-all duration-300"
                    placeholder="请输入您的密码"
                  />
                  <button
                    type="button"
                    @click="loginForm.showPassword = !loginForm.showPassword"
                    class="absolute inset-y-0 right-0 flex items-center pr-3 text-gray-400 hover:text-gray-600 transition-colors duration-300"
                  >
                    <i
                      :class="loginForm.showPassword ? 'fa-solid fa-eye-slash' : 'fa-solid fa-eye'"
                    ></i>
                  </button>
                </div>
              </div>

              <div class="flex items-center mb-8">
                <input
                  id="remember-me"
                  type="checkbox"
                  class="w-4 h-4 text-primary border-gray-300 rounded focus:ring-primary"
                />
                <label for="remember-me" class="ml-2 block text-sm text-gray-700">记住我</label>
              </div>

              <button
                type="submit"
                class="w-full py-3 px-4 bg-gradient hover:opacity-95 text-white font-medium rounded-lg transition-all duration-300 transform hover:-translate-y-1 hover:shadow-lg focus:outline-none focus:ring-2 focus:ring-primary/50"
              >
                登录
              </button>

              <div class="mt-6 text-center">
                <p class="text-gray-600">
                  没有账户?
                  <button
                    type="button"
                    @click="showLogin = false"
                    class="text-primary font-medium hover:text-primary/80 transition-colors duration-300"
                  >
                    立即注册
                  </button>
                </p>
              </div>
            </form>
          </div>

          <!-- 注册表单 -->
          <div v-show="!showLogin" class="form-transition">
            <h2 class="text-2xl font-bold text-dark mb-6">创建账户</h2>
            <p class="text-gray-500 mb-8">请填写以下信息注册新账户</p>

            <form @submit.prevent="register">
              <div class="mb-6">
                <label for="register-name" class="block text-sm font-medium text-gray-700 mb-2"
                  >用户名</label
                >
                <div class="relative">
                  <div
                    class="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none text-gray-400"
                  >
                    <i class="fa-solid fa-user"></i>
                  </div>
                  <input
                    type="text"
                    id="register-name"
                    v-model="registerForm.name"
                    class="w-full pl-10 pr-4 py-3 rounded-lg border border-gray-300 input-focus focus:ring-2 focus:ring-primary/30 focus:border-primary outline-none transition-all duration-300"
                    placeholder="请输入您的用户名"
                  />
                </div>
              </div>

              <div class="mb-6">
                <label for="register-email" class="block text-sm font-medium text-gray-700 mb-2"
                  >邮箱</label
                >
                <div class="relative">
                  <div
                    class="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none text-gray-400"
                  >
                    <i class="fa-solid fa-envelope"></i>
                  </div>
                  <input
                    type="email"
                    id="register-email"
                    v-model="registerForm.email"
                    class="w-full pl-10 pr-4 py-3 rounded-lg border border-gray-300 input-focus focus:ring-2 focus:ring-primary/30 focus:border-primary outline-none transition-all duration-300"
                    placeholder="请输入您的邮箱"
                  />
                </div>
              </div>

              <div class="mb-6">
                <label for="register-password" class="block text-sm font-medium text-gray-700 mb-2"
                  >密码</label
                >
                <div class="relative">
                  <div
                    class="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none text-gray-400"
                  >
                    <i class="fa-solid fa-lock"></i>
                  </div>
                  <input
                    :type="registerForm.showPassword ? 'text' : 'password'"
                    id="register-password"
                    v-model="registerForm.password"
                    class="w-full pl-10 pr-10 py-3 rounded-lg border border-gray-300 input-focus focus:ring-2 focus:ring-primary/30 focus:border-primary outline-none transition-all duration-300"
                    placeholder="请输入密码"
                  />
                  <button
                    type="button"
                    @click="registerForm.showPassword = !registerForm.showPassword"
                    class="absolute inset-y-0 right-0 flex items-center pr-3 text-gray-400 hover:text-gray-600 transition-colors duration-300"
                  >
                    <i
                      :class="
                        registerForm.showPassword ? 'fa-solid fa-eye-slash' : 'fa-solid fa-eye'
                      "
                    ></i>
                  </button>
                </div>
              </div>

              <div class="mb-8">
                <label
                  for="register-confirm-password"
                  class="block text-sm font-medium text-gray-700 mb-2"
                  >确认密码</label
                >
                <div class="relative">
                  <div
                    class="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none text-gray-400"
                  >
                    <i class="fa-solid fa-lock"></i>
                  </div>
                  <input
                    :type="registerForm.showConfirmPassword ? 'text' : 'password'"
                    id="register-confirm-password"
                    v-model="registerForm.confirmPassword"
                    class="w-full pl-10 pr-10 py-3 rounded-lg border border-gray-300 input-focus focus:ring-2 focus:ring-primary/30 focus:border-primary outline-none transition-all duration-300"
                    placeholder="请再次输入密码"
                  />
                  <button
                    type="button"
                    @click="registerForm.showConfirmPassword = !registerForm.showConfirmPassword"
                    class="absolute inset-y-0 right-0 flex items-center pr-3 text-gray-400 hover:text-gray-600 transition-colors duration-300"
                  >
                    <i
                      :class="
                        registerForm.showConfirmPassword
                          ? 'fa-solid fa-eye-slash'
                          : 'fa-solid fa-eye'
                      "
                    ></i>
                  </button>
                </div>
              </div>

              <button
                type="submit"
                class="w-full py-3 px-4 bg-gradient hover:opacity-95 text-white font-medium rounded-lg transition-all duration-300 transform hover:-translate-y-1 hover:shadow-lg focus:outline-none focus:ring-2 focus:ring-primary/50"
              >
                注册
              </button>

              <div class="mt-6 text-center">
                <p class="text-gray-600">
                  已有账户?
                  <button
                    type="button"
                    @click="showLogin = true"
                    class="text-primary font-medium hover:text-primary/80 transition-colors duration-300"
                  >
                    立即登录
                  </button>
                </p>
              </div>
            </form>
          </div>
        </div>
      </div>
    </div>

    <!-- 通知组件 -->
    <div
      v-if="notification.show"
      class="fixed top-4 right-4 bg-white rounded-lg shadow-xl p-4 flex items-center gap-3 max-w-sm transform transition-all duration-500 ease-in-out"
      :class="{ 'translate-x-0': notification.show, 'translate-x-full': !notification.show }"
    >
      <div
        class="w-10 h-10 rounded-full flex items-center justify-center"
        :class="{
          'bg-green-100 text-green-500': notification.type === 'success',
          'bg-red-100 text-red-500': notification.type === 'error',
        }"
      >
        <i
          :class="{
            'fa-solid fa-check': notification.type === 'success',
            'fa-solid fa-exclamation-triangle': notification.type === 'error',
          }"
        ></i>
      </div>
      <div>
        <h4
          class="font-medium text-dark"
          :class="{
            'text-green-500': notification.type === 'success',
            'text-red-500': notification.type === 'error',
          }"
        >
          {{ notification.title }}
        </h4>
        <p class="text-sm text-gray-600">{{ notification.message }}</p>
      </div>
      <button @click="hideNotification" class="ml-auto text-gray-400 hover:text-gray-600">
        <i class="fa-solid fa-times"></i>
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'

// 表单状态
const showLogin = ref(true)

const loginForm = reactive({
  email: '',
  password: '',
  showPassword: false,
})

const registerForm = reactive({
  name: '',
  email: '',
  password: '',
  confirmPassword: '',
  showPassword: false,
  showConfirmPassword: false,
})

// 通知状态
const notification = reactive({
  show: false,
  type: 'success',
  title: '',
  message: '',
})

// 显示通知
const showNotification = (type, title, message) => {
  notification.type = type
  notification.title = title
  notification.message = message
  notification.show = true

  // 3秒后自动隐藏
  setTimeout(() => {
    hideNotification()
  }, 3000)
}

// 隐藏通知
const hideNotification = () => {
  notification.show = false
}

// 登录处理
const login = () => {
  // 表单验证
  if (!loginForm.email || !loginForm.password) {
    showNotification('error', '登录失败', '请填写邮箱和密码')
    return
  }

  // 模拟登录请求
  setTimeout(() => {
    showNotification('success', '登录成功', '欢迎回来，您已成功登录')
    // 登录成功后的操作
  }, 1000)
}

// 注册处理
const register = () => {
  // 表单验证
  if (
    !registerForm.name ||
    !registerForm.email ||
    !registerForm.password ||
    !registerForm.confirmPassword
  ) {
    showNotification('error', '注册失败', '请填写所有必填字段')
    return
  }

  if (registerForm.password !== registerForm.confirmPassword) {
    showNotification('error', '注册失败', '两次输入的密码不一致')
    return
  }

  // 模拟注册请求
  setTimeout(() => {
    showNotification('success', '注册成功', '您已成功注册账户，请登录')
    // 注册成功后的操作
    showLogin.value = true
  }, 1000)
}
</script>

<style scoped>
.animate-float {
  animation: float 6s ease-in-out infinite;
}

@keyframes float {
  0% {
    transform: translateY(0px);
  }
  50% {
    transform: translateY(-20px);
  }
  100% {
    transform: translateY(0px);
  }
}

.form-transition {
  transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
}

.input-focus {
  transition: all 0.3s ease;
}

.input-focus:focus {
  transform: translateY(-2px);
  box-shadow:
    0 10px 15px -3px rgba(0, 0, 0, 0.1),
    0 4px 6px -2px rgba(0, 0, 0, 0.05);
}
</style>

<style>
@layer utilities {
  .content-auto {
    content-visibility: auto;
  }
  .text-shadow {
    text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  }
  .card-shadow {
    box-shadow:
      0 10px 25px -5px rgba(0, 0, 0, 0.1),
      0 8px 10px -6px rgba(0, 0, 0, 0.05);
  }
  .bg-gradient {
    background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
  }
}
</style>
