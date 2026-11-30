<script setup lang="ts">
import type { Category, Paginated, ProductListItem, Series } from '~/types/catalog'

const route = useRoute()
const apiBase = useApiBase()
const slug = String(route.params.slug)

definePageMeta({ key: (route) => route.fullPath })

const { data: series, error } = await useFetch<Series>(`/series/${slug}/`, {
  baseURL: apiBase,
  key: `series-${slug}`,
})

if (error.value) {
  throw createError({
    statusCode: error.value.statusCode ?? 502,
    statusMessage:
      error.value.statusCode === 404 ? 'Серия не найдена' : 'Сервис каталога временно недоступен',
  })
}

if (!series.value) {
  throw createError({ statusCode: 404, statusMessage: 'Серия не найдена' })
}

const page = computed(() => Number(route.query.page ?? 1))

const { data: products } = await useFetch<Paginated<ProductListItem>>('/products/', {
  baseURL: apiBase,
  query: { series: slug, page },
  key: `series-${slug}-products-${page.value}`,
})

const { data: categories } = await useFetch<Paginated<Category>>('/categories/', {
  baseURL: apiBase,
  key: 'series-categories',
})

const categoryNames = computed(
  () => new Map((categories.value?.results ?? []).map((item) => [item.slug, item.name])),
)

function categoryName(slugValue: string): string {
  return categoryNames.value.get(slugValue) ?? slugValue
}

const totalPages = computed(() => Math.ceil((products.value?.count ?? 0) / 20))

useSeoMeta({
  title: series.value.seo_title || `${series.value.name} — DS PROAUDIO`,
  description:
    series.value.seo_description ||
    `Модели серии ${series.value.name}: характеристики, изображения и документы.`,
})
</script>

<template>
  <div class="container">
    <nav class="breadcrumbs">
      <NuxtLink to="/">Главная</NuxtLink>
      <span>/</span>
      <NuxtLink to="/catalog">Каталог</NuxtLink>
      <span>/</span>
      <span>{{ series!.name }}</span>
    </nav>

    <h1 class="page-title">{{ series!.name }}</h1>
    <p class="page-lead">Моделей в серии: {{ products?.count ?? 0 }}</p>

    <!-- eslint-disable-next-line vue/no-v-html -- HTML из CMS Wagtail, редактор доверенный -->
    <div v-if="series!.description" class="rich page-description" v-html="series!.description" />

    <div v-if="series!.categories.length" class="tags section">
      <NuxtLink
        v-for="category in series!.categories"
        :key="category"
        :to="`/catalog/${category}`"
        class="tag tag--muted"
      >
        {{ categoryName(category) }}
      </NuxtLink>
    </div>

    <section class="section">
      <div v-if="products?.results.length" class="grid grid--products">
        <ProductCard
          v-for="product in products.results"
          :key="product.slug"
          :product="product"
        />
      </div>
      <p v-else class="muted">В этой серии пока нет опубликованных товаров.</p>

      <nav v-if="totalPages > 1" class="pagination">
        <NuxtLink v-if="page > 1" :to="{ query: { page: page - 1 } }" class="pagination__link">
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
