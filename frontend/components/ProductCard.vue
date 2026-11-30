<script setup lang="ts">
import type { ProductListItem } from '~/types/catalog'

const props = defineProps<{ product: ProductListItem }>()

const seriesLabel = computed(() =>
  props.product.series_name ? props.product.series_name.replace(/^Серия\s+/i, '') : '',
)
</script>

<template>
  <NuxtLink :to="`/product/${product.slug}`" class="product-card">
    <div class="product-card__media">
      <img
        v-if="product.image"
        :src="product.image.url"
        :alt="product.image.alt || product.name"
        :width="product.image.width"
        :height="product.image.height"
        loading="lazy"
        decoding="async"
      >
      <span v-else class="product-card__empty">нет фото</span>
    </div>

    <div class="product-card__body">
      <span v-if="seriesLabel" class="product-card__tag">{{ seriesLabel }}</span>
      <h3 class="product-card__title">{{ product.short_name }}</h3>
      <span v-if="product.product_type" class="product-card__type">{{ product.product_type }}</span>
      <p class="product-card__text">{{ product.short_description }}</p>
    </div>
  </NuxtLink>
</template>

<style scoped>
.product-card {
  display: flex;
  flex-direction: column;
  overflow: hidden;
  color: var(--text);
  text-decoration: none;
  background: var(--panel);
  border: 1px solid var(--border);
  border-radius: 14px;
  transition: border-color 0.15s ease, transform 0.15s ease;
}

.product-card:hover {
  border-color: var(--accent);
  transform: translateY(-2px);
}

.product-card__media {
  display: flex;
  align-items: center;
  justify-content: center;
  aspect-ratio: 16 / 10;
  background: #14141a;
}

.product-card__media img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

.product-card__empty {
  font-size: 12px;
  color: var(--muted);
}

.product-card__body {
  display: flex;
  flex-direction: column;
  gap: 6px;
  padding: 16px;
}

.product-card__tag {
  align-self: flex-start;
  padding: 3px 8px;
  font-size: 10px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
  border: 1px solid var(--border);
  border-radius: 999px;
}

.product-card__title {
  margin: 2px 0 0;
  font-size: 17px;
  font-weight: 600;
  line-height: 1.25;
}

.product-card__type {
  font-size: 12px;
  color: var(--muted);
}

.product-card__text {
  display: -webkit-box;
  margin: 6px 0 0;
  overflow: hidden;
  font-size: 12px;
  line-height: 1.45;
  color: var(--muted);
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}
</style>
