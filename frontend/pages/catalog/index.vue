<script setup lang="ts">
import type { Category, Paginated } from '~/types/catalog'

const apiBase = useApiBase()

const { data: categories } = await useFetch<Paginated<Category>>('/categories/', {
  baseURL: apiBase,
  key: 'catalog-categories',
})

useSeoMeta({
  title: 'Каталог продукции — DS PROAUDIO',
  description: 'Категории акустических систем, усилителей и аксессуаров DS PROAUDIO.',
})
</script>

<template>
  <div class="container">
    <nav class="breadcrumbs">
      <NuxtLink to="/">Главная</NuxtLink>
      <span>/</span>
      <span>Каталог</span>
    </nav>

    <h1 class="page-title">Каталог продукции</h1>
    <p class="page-lead">
      11 категорий: от линейных массивов и точечных источников до усилителей и аксессуаров.
    </p>

    <div v-if="categories?.results.length" class="grid grid--categories">
      <CategoryCard
        v-for="category in categories.results"
        :key="category.slug"
        :category="category"
      />
    </div>
    <p v-else class="muted">Каталог временно недоступен.</p>
  </div>
</template>
