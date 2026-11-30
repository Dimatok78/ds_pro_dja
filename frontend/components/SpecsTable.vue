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
    <section v-for="[group, items] in groups" :key="group" class="specs__group">
      <h3 v-if="group !== 'Характеристики'" class="specs__group-title">{{ group }}</h3>

      <table class="specs__table">
        <tbody>
          <tr v-for="spec in items" :key="spec.name">
            <th>{{ spec.name }}</th>
            <td>{{ spec.value }}</td>
          </tr>
        </tbody>
      </table>
    </section>
  </div>

  <p v-else class="specs__empty">Характеристики для этой модели ещё не заполнены.</p>
</template>

<style scoped>
.specs {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.specs__table {
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
}

.specs__table th,
.specs__table td {
  padding: 10px 12px;
  text-align: left;
  vertical-align: top;
  border-bottom: 1px solid var(--border);
}

.specs__table th {
  width: 46%;
  font-weight: 500;
  color: var(--muted);
  white-space: pre-line;
}

.specs__table td {
  white-space: pre-line;
}

.specs__group-title {
  margin: 0 0 8px;
  font-size: 13px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
}

.specs__empty {
  color: var(--muted);
}
</style>
