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
  <div class="wrap">
    <nav class="crumbs">
      <NuxtLink to="/">Главная</NuxtLink>
      <span>/</span>
      <span>Каталог</span>
    </nav>

    <header class="page-head">
      <p class="page-head__kicker">Продукция</p>
      <h1>Каталог</h1>
      <p class="page-head__lead">
        11 категорий: от линейных массивов и точечных источников до усилителей и аксессуаров.
      </p>
    </header>

    <section class="section">
      <div v-if="categories?.results.length" class="cat-grid">
        <CategoryCard
          v-for="category in categories.results"
          :key="category.slug"
          :category="category"
        />
      </div>
      <p v-else class="muted">Каталог временно недоступен.</p>
    </section>
  </div>
</template>
