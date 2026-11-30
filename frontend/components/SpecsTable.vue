<script setup lang="ts">
import type { ProductSpec } from '~/types/catalog'

const props = defineProps<{ specs: ProductSpec[] }>()

const groups = computed(() => {
  const result = new Map<string, ProductSpec[]>()
  for (const spec of props.specs) {
    const key = spec.group || 'Характеристики'
    const list = result.get(key) ?? []
    list.push(spec)
    result.set(key, list)
  }
  return Array.from(result.entries())
})
</script>

<template>
  <div v-if="specs.length" class="specs">
    <section v-for="[group, items] in groups" :key="group">
      <h3 v-if="group !== 'Характеристики'" class="specs__group-title">{{ group }}</h3>
      <table class="pd-specs">
        <tbody>
          <tr v-for="spec in items" :key="spec.name">
            <th>{{ spec.name }}</th>
            <td>{{ spec.value }}</td>
          </tr>
        </tbody>
      </table>
    </section>
  </div>

  <p v-else class="muted">Характеристики для этой модели ещё не заполнены.</p>
</template>

<style scoped>
.specs {
  display: flex;
  flex-direction: column;
  gap: 28px;
}

.specs__group-title {
  margin: 0 0 10px;
  font-family: 'PT Mono', monospace;
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #6f6f73;
}
</style>
