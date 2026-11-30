<script setup lang="ts">
import type { Category } from '~/types/catalog'

defineProps<{ category: Category }>()
</script>

<template>
  <NuxtLink :to="`/catalog/${category.slug}`" class="category-card">
    <span class="category-card__count">{{ category.products_count }}</span>
    <h3 class="category-card__title">{{ category.name }}</h3>
    <span class="category-card__arrow" aria-hidden="true">→</span>
  </NuxtLink>
</template>

<style scoped>
.category-card {
  position: relative;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 140px;
  padding: 20px;
  color: var(--text);
  text-decoration: none;
  background: var(--panel);
  border: 1px solid var(--border);
  border-radius: 14px;
  transition: border-color 0.15s ease, transform 0.15s ease;
}

.category-card:hover {
  border-color: var(--accent);
  transform: translateY(-2px);
}

.category-card__count {
  font-size: 12px;
  color: var(--muted);
}

.category-card__title {
  margin: 12px 0 0;
  font-size: 17px;
  font-weight: 600;
  line-height: 1.3;
}

.category-card__arrow {
  position: absolute;
  right: 18px;
  bottom: 16px;
  color: var(--accent);
  opacity: 0;
  transition: opacity 0.15s ease;
}

.category-card:hover .category-card__arrow {
  opacity: 1;
}
</style>
