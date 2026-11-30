<script setup lang="ts">
import type { Category } from '~/types/catalog'

defineProps<{ category: Category }>()
</script>

<template>
  <NuxtLink :to="`/catalog/${category.slug}`" class="cat-card">
    <span class="cat-card__count">{{ category.products_count }} моделей</span>
    <span class="cat-card__title">{{ category.name }}</span>
  </NuxtLink>
</template>
