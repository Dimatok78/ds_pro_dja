<script setup lang="ts">
import type { Category, Paginated, ProductListItem, Series } from '~/types/catalog'

const route = useRoute()
const apiBase = useApiBase()
const slug = String(route.params.category)

definePageMeta({ key: (route) => route.fullPath })

const { data: category, error } = await useFetch<Category>(`/categories/${slug}/`, {
  baseURL: apiBase,
  key: `category-${slug}`,
})

if (error.value) {
  throw createError({
    statusCode: error.value.statusCode ?? 502,
    statusMessage:
      error.value.statusCode === 404 ? 'Категория не найдена' : 'Сервис каталога временно недоступен',
  })
}

if (!category.value) {
  throw createError({ statusCode: 404, statusMessage: 'Категория не найдена' })
}

const page = computed(() => Number(route.query.page ?? 1))

const { data: products } = await useFetch<Paginated<ProductListItem>>('/products/', {
  baseURL: apiBase,
  query: { category: slug, page },
  key: `category-${slug}-products-${page.value}`,
})

const { data: series } = await useFetch<Paginated<Series>>('/series/', {
  baseURL: apiBase,
  query: { category: slug },
  key: `category-${slug}-series`,
})

const totalPages = computed(() => Math.ceil((products.value?.count ?? 0) / 20))

useSeoMeta({
  title: category.value.seo_title || `${category.value.name} — DS PROAUDIO`,
  description:
    category.value.seo_description ||
    category.value.description.replace(/<[^>]+>/g, ' ').slice(0, 160),
})
</script>

<template>
  <div class="wrap">
    <nav class="crumbs">
      <NuxtLink to="/">Главная</NuxtLink>
      <span>/</span>
      <NuxtLink to="/catalog">Каталог</NuxtLink>
      <span>/</span>
      <span>{{ category!.name }}</span>
    </nav>

    <header class="page-head">
      <p class="page-head__kicker">Категория</p>
      <h1>{{ category!.name }}</h1>
      <p class="page-head__lead">Моделей в категории: {{ products?.count ?? 0 }}</p>
    </header>

    <div v-if="series?.results.length" class="tags">
      <NuxtLink
        v-for="item in series.results"
        :key="item.slug"
        :to="`/series/${item.slug}`"
        class="tag"
      >
        {{ item.name }}
        <span class="tag__count">{{ item.products_count }}</span>
      </NuxtLink>
    </div>

    <section class="section">
      <div v-if="products?.results.length" class="pr-grid">
        <ProductCard
          v-for="product in products.results"
          :key="product.slug"
          :product="product"
        />
      </div>
      <p v-else class="muted">В этой категории пока нет опубликованных товаров.</p>

      <nav v-if="totalPages > 1" class="pagination">
        <NuxtLink v-if="page > 1" :to="{ query: { page: page - 1 } }">← Назад</NuxtLink>
        <span class="muted">Страница {{ page }} из {{ totalPages }}</span>
        <NuxtLink v-if="page < totalPages" :to="{ query: { page: page + 1 } }">Вперёд →</NuxtLink>
      </nav>
    </section>
  </div>
</template>
