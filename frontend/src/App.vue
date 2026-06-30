<template>
  <div class="min-h-screen bg-gray-50 dark:bg-gray-950 transition-colors duration-300">
    <!-- Header with theme toggle -->
    <div class="bg-white dark:bg-gray-900 border-b border-gray-200 dark:border-gray-800 px-6 py-4 flex justify-between items-center">
      <h1 class="text-2xl font-bold text-primary-600 dark:text-primary-400">Scientist</h1>
      <button
        @click="toggleDarkMode"
        class="p-2 rounded-lg bg-gray-200 dark:bg-gray-800 text-gray-800 dark:text-gray-200 hover:bg-gray-300 dark:hover:bg-gray-700 transition-colors"
        :title="`Switch to ${isDarkMode ? 'light' : 'dark'} mode`"
      >
        {{ isDarkMode ? '☀️' : '🌙' }}
      </button>
    </div>

    <!-- Main content -->
    <div class="max-w-4xl mx-auto px-6 py-12">
      <div class="bg-white dark:bg-gray-900 rounded-xl shadow-lg overflow-hidden">
        <!-- Tabs -->
        <div class="flex border-b border-gray-200 dark:border-gray-800">
          <button
            v-for="tab in tabs"
            :key="tab.key"
            :class="['tab-button flex-1', { active: activeTab === tab.key }]"
            @click="activeTab = tab.key"
          >
            {{ tab.label }}
          </button>
        </div>

        <!-- Tab content -->
        <div class="tab-panel">
          <transition name="tab-fade" mode="out-in">
            <div :key="activeTab" class="tab-content">
              <h1>{{ activeTabLabel }}</h1>
              <p class="tab-copy">
                {{ activeTabText }}
              </p>
            </div>
          </transition>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  setup() {
    const tabs = [
      { key: 'home', label: 'HOME', text: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Curabitur sit amet lacus ut est consequat commodo.' },
      { key: 'work', label: 'MY WORK', text: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Duis placerat, risus non suscipit sollicitudin, nulla erat.' },
      { key: 'life', label: 'MY LIFE', text: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Pellentesque habitant morbi tristique senectus et netus.' },
      { key: 'contact', label: 'CONTACT', text: 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Etiam ac felis sit amet tellus faucibus fringilla.' }
    ]

    const activeTab = ref('home')
    const isDarkMode = ref(false)

    const activeTabLabel = computed(() => tabs.find(tab => tab.key === activeTab.value)?.label || '')
    const activeTabText = computed(() => tabs.find(tab => tab.key === activeTab.value)?.text || '')
    const activeTabIndex = computed(() => tabs.findIndex(tab => tab.key === activeTab.value))

    const toggleDarkMode = () => {
      isDarkMode.value = !isDarkMode.value
      const html = document.documentElement
      if (isDarkMode.value) {
        html.classList.add('dark')
        localStorage.setItem('theme', 'dark')
      } else {
        html.classList.remove('dark')
        localStorage.setItem('theme', 'light')
      }
    }

    onMounted(() => {
      const savedTheme = localStorage.getItem('theme')
      const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches
      const shouldBeDark = savedTheme === 'dark' || (savedTheme === null && prefersDark)
      
      isDarkMode.value = shouldBeDark
      if (shouldBeDark) {
        document.documentElement.classList.add('dark')
      }
    })

    return { tabs, activeTab, activeTabLabel, activeTabText, activeTabIndex, isDarkMode, toggleDarkMode }
  }
}
</script>

<style scoped>
.tab-fade-enter-active,
.tab-fade-leave-active {
  transition: opacity 0.3s ease;
}

.tab-fade-enter-from,
.tab-fade-leave-to {
  opacity: 0;
}
</style>
