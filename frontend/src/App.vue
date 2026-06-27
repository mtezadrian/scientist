<template>
  <div style="max-width:700px;margin:40px auto;font-family:Arial,Helvetica,sans-serif">
    <h1>Items</h1>
    <div>
      <input v-model="name" placeholder="New item name" />
      <button @click="add">Add</button>
    </div>
    <ItemList :items="items" @delete="remove" />
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import ItemList from './components/ItemList.vue'

export default {
  components: { ItemList },
  setup() {
    const items = ref([])
    const name = ref('')

    const load = async () => {
      const res = await axios.get('/api/items')
      items.value = res.data
    }

    const add = async () => {
      if (!name.value) return
      const res = await axios.post('/api/items', { name: name.value })
      items.value.push(res.data)
      name.value = ''
    }

    const remove = async (id) => {
      await axios.delete(`/api/items/${id}`)
      items.value = items.value.filter(i => i.id !== id)
    }

    onMounted(load)

    return { items, name, add, remove }
  }
}
</script>

<style>
input { padding:6px; margin-right:8px }
button { padding:6px 10px }
</style>
