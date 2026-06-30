<template>
  <ul class="space-y-2">
    <li
      v-for="item in items"
      :key="item.id"
      class="flex items-center justify-between p-4 bg-gray-100 dark:bg-gray-800 rounded-lg hover:bg-gray-200 dark:hover:bg-gray-700 transition-colors"
    >
      <span class="text-gray-900 dark:text-white font-medium">{{ item.name }}</span>
      <button
        @click="$emit('delete', item.id)"
        class="px-3 py-1 bg-red-500 hover:bg-red-600 text-white rounded transition-colors text-sm font-medium"
      >
        Delete
      </button>
    </li>
  </ul>
</template>

<script>
export default {
  props: { 
    items: { 
      type: Array, 
      default: () => [] 
    } 
  },
  emits: ['delete']
}
</script>
