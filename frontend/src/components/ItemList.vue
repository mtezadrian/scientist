<template>
  <ul>
    <li v-for="item in items" :key="item.id" style="margin:8px 0">
      {{ item.name }}
      <button @click="$emit('delete', item.id)" style="margin-left:12px">Delete</button>
    </li>
  </ul>
</template>

<script>
export default {
  props: { items: { type: Array, default: () => [] } }
}
</script>
