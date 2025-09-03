<template>
  <div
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
    <button @click="$emit('close')" class="ml-auto text-gray-400 hover:text-gray-600">
      <i class="fa-solid fa-times"></i>
    </button>
  </div>
</template>

<script setup lang="ts">
interface NotificationProps {
  notification: {
    show: boolean
    type: 'success' | 'error'
    title: string
    message: string
  }
}

defineProps<NotificationProps>()
defineEmits(['close'])
</script>
