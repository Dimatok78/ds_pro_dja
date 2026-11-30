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
  title: `${category.value.name} — каталог DS PROAUDIO`,
  description:
    category.value.seo_description || category.value.description.replace(/<[^>]+>/g, ' ').slice(0, 160),
})
</script>

<template>
  <div class="container">
    <nav class="breadcrumbs">
      <NuxtLink to="/">Главная</NuxtLink>
      <span>/</span>
      <NuxtLink to="/catalog">Каталог</NuxtLink>
      <span>/</span>
      <span>{{ category!.name }}</span>
    </nav>

    <h1 class="page-title">{{ category!.name }}</h1>
    <p class="page-lead">Товаров в категории: {{ products?.count ?? 0 }}</p>

    <!-- eslint-disable-next-line vue/no-v-html -- HTML из CMS Wagtail, редактор доверенный -->
    <div v-if="category!.description" class="rich page-description" v-html="category!.description" />

    <section v-if="series?.results.length" class="section">
      <h2 class="section__title">Серии</h2>
      <div class="tags">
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
    </section>

    <section class="section">
      <h2 class="section__title">Товары</h2>

      <div v-if="products?.results.length" class="grid grid--products">
        <ProductCard
          v-for="product in products.results"
          :key="product.slug"
          :product="product"
        />
      </div>
      <p v-else class="muted">В этой категории пока нет опубликованных товаров.</p>

      <nav v-if="totalPages > 1" class="pagination">
        <NuxtLink
          v-if="page > 1"
          :to="{ query: { page: page - 1 } }"
          class="pagination__link"
        >
          ← Назад
        </NuxtLink>
        <span class="pagination__current">Страница {{ page }} из {{ totalPages }}</span>
        <NuxtLink
          v-if="page < totalPages"
          :to="{ query: { page: page + 1 } }"
          class="pagination__link"
        >
          Вперёд →
        </NuxtLink>
      </nav>
    </section>
  </div>
</template>
