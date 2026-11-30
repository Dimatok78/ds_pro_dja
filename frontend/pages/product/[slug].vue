<script setup lang="ts">
import type { ProductDetail } from '~/types/catalog'

const route = useRoute()
const apiBase = useApiBase()
const slug = String(route.params.slug)

const { data: product, error } = await useFetch<ProductDetail>(`/products/${slug}/`, {
  baseURL: apiBase,
  // Ключ фиксирован: на сервере и в браузере baseURL разный, из-за этого
  // автоматический ключ не совпадал и гидратация теряла данные.
  key: `product-${slug}`,
})

if (error.value) {
  throw createError({
    statusCode: error.value.statusCode ?? 502,
    statusMessage:
      error.value.statusCode === 404 ? 'Товар не найден' : 'Сервис каталога временно недоступен',
  })
}

if (!product.value) {
  throw createError({ statusCode: 404, statusMessage: 'Товар не найден' })
}

const categorySlug = computed(() => product.value?.categories[0] ?? null)
const categoryName = computed(() => product.value?.category_names[0] ?? null)

useSeoMeta({
  title: product.value.seo_title || `${product.value.name} — DS PROAUDIO`,
  description: product.value.seo_description || product.value.short_description.slice(0, 160),
})
</script>

<template>
  <div class="container">
    <nav class="breadcrumbs">
      <NuxtLink to="/">Главная</NuxtLink>
      <span>/</span>
      <NuxtLink to="/catalog">Каталог</NuxtLink>
      <template v-if="categorySlug">
        <span>/</span>
        <NuxtLink :to="`/catalog/${categorySlug}`">{{ categoryName }}</NuxtLink>
      </template>
      <span>/</span>
      <span>{{ product!.name }}</span>
    </nav>

    <div class="product">
      <div class="product__media">
        <ProductGallery :images="product!.images" :title="product!.name" />
      </div>

      <div class="product__info">
        <div v-if="product!.series" class="tags tags--tight">
          <NuxtLink :to="`/series/${product!.series}`" class="tag">
            {{ product!.series_name }}
          </NuxtLink>
        </div>

        <h1 class="page-title">{{ product!.name }}</h1>
        <p v-if="product!.product_type" class="product__type">{{ product!.product_type }}</p>

        <p class="product__short">{{ product!.short_description }}</p>

        <p class="product__sku">Артикул: {{ product!.sku }}</p>

        <div class="tags">
          <NuxtLink
            v-for="(category, index) in product!.categories"
            :key="category"
            :to="`/catalog/${category}`"
            class="tag tag--muted"
          >
            {{ product!.category_names[index] ?? category }}
          </NuxtLink>
        </div>

        <div v-if="product!.documents.length" class="docs">
          <h2 class="docs__title">Документы</h2>
          <ul class="docs__list">
            <li v-for="document in product!.documents" :key="document.id">
              <a :href="document.url" target="_blank" rel="noopener">
                {{ document.title }}
                <span class="docs__kind">{{ document.kind_display }}</span>
              </a>
            </li>
          </ul>
        </div>
      </div>
    </div>

    <section class="section">
      <h2 class="section__title">Характеристики</h2>
      <SpecsTable :specs="product!.specs" />
    </section>

    <section v-if="product!.description" class="section">
      <h2 class="section__title">Описание</h2>
      <!-- eslint-disable-next-line vue/no-v-html -- HTML из CMS Wagtail, редактор доверенный -->
      <div class="rich" v-html="product!.description" />
    </section>
  </div>
</template>
