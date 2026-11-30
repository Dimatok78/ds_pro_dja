<script setup lang="ts">
import type { ProductDetail } from '~/types/catalog'

const route = useRoute()
const apiBase = useApiBase()
const slug = String(route.params.slug)

const { data: product, error } = await useFetch<ProductDetail>(`/products/${slug}/`, {
  baseURL: apiBase,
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
  <div>
    <div class="crumb-bar">
      <div class="wrap">
        <nav class="crumbs">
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
      </div>
    </div>

    <div class="wrap">
      <div class="pd">
        <div class="pd__media">
          <ProductGallery :images="product!.images" :title="product!.name" />
        </div>

        <div>
          <div v-if="product!.series" class="pd__tags">
            <NuxtLink :to="`/series/${product!.series}`" class="pd__tag">
              {{ product!.series_name }}
            </NuxtLink>
          </div>

          <h1>{{ product!.name }}</h1>
          <p v-if="product!.product_type" class="pd__type">{{ product!.product_type }}</p>
          <p class="pd__short">{{ product!.short_description }}</p>
          <p class="pd__sku">Артикул: {{ product!.sku }}</p>

          <div class="tags">
            <NuxtLink
              v-for="(category, index) in product!.categories"
              :key="category"
              :to="`/catalog/${category}`"
              class="tag"
            >
              {{ product!.category_names[index] ?? category }}
            </NuxtLink>
          </div>

          <div class="pd__cta">
            <a class="btn btn--dark" href="mailto:info@ds-proaudio.ru?subject=Запрос цены">Запросить цену</a>
            <a class="btn btn--outline" href="mailto:info@ds-proaudio.ru?subject=Консультация">
              Консультация по объекту
            </a>
          </div>

          <div v-if="product!.documents.length" class="pd__docs">
            <h2>Документы</h2>
            <a
              v-for="document in product!.documents"
              :key="document.id"
              class="pd__doc"
              :href="document.url"
              target="_blank"
              rel="noopener"
            >
              {{ document.title }}
              <span>{{ document.kind_display }}</span>
            </a>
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
  </div>
</template>
